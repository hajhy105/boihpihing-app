import Foundation
import WebKit
import UniformTypeIdentifiers

/// app://localhost/<경로> 요청을 앱 번들 안의 www/<경로> 파일로 돌려준다.
/// (안드로이드의 WebViewAssetLoader — https://appassets.androidplatform.net/assets/ 와 같은 역할)
final class LocalSchemeHandler: NSObject, WKURLSchemeHandler {
    static let scheme = "app"

    private lazy var root: URL? = Bundle.main.resourceURL?.appendingPathComponent("www", isDirectory: true)

    func webView(_ webView: WKWebView, start task: WKURLSchemeTask) {
        guard let url = task.request.url, let root = root else {
            return task.didFailWithError(URLError(.badURL))
        }
        var path = url.path
        if path.isEmpty || path == "/" { path = "/index.html" }
        let file = root.appendingPathComponent(String(path.dropFirst())).standardizedFileURL
        // www 폴더 밖은 열지 않는다
        guard file.path.hasPrefix(root.standardizedFileURL.path),
              let data = try? Data(contentsOf: file) else {
            let r = HTTPURLResponse(url: url, statusCode: 404, httpVersion: "HTTP/1.1", headerFields: nil)!
            task.didReceive(r)
            task.didReceive(Data())
            return task.didFinish()
        }
        let known = ["woff2": "font/woff2", "woff": "font/woff", "css": "text/css", "html": "text/html", "js": "text/javascript"]
        let mime = known[file.pathExtension.lowercased()]
            ?? UTType(filenameExtension: file.pathExtension)?.preferredMIMEType ?? "application/octet-stream"
        let headers = [
            "Content-Type": mime.hasPrefix("text/") ? "\(mime); charset=utf-8" : mime,
            "Content-Length": "\(data.count)",
            "Cache-Control": "no-cache",
        ]
        let r = HTTPURLResponse(url: url, statusCode: 200, httpVersion: "HTTP/1.1", headerFields: headers)!
        task.didReceive(r)
        task.didReceive(data)
        task.didFinish()
    }

    func webView(_ webView: WKWebView, stop task: WKURLSchemeTask) {}
}
