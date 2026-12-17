import UIKit
import WebKit

/// 게임 화면. 앱 안에 넣은 www/index.html 을 app://localhost/index.html 주소로 띄운다.
/// file:// 로 열면 기록(localStorage)이 지워질 수 있어서, 안드로이드(appassets 주소)처럼 앱 전용 주소를 쓴다.
final class GameViewController: UIViewController, WKNavigationDelegate, WKScriptMessageHandler, WKUIDelegate {

    private var webView: WKWebView!
    private var shown = false
    private let haptic = UIImpactFeedbackGenerator(style: .medium)

    override var prefersStatusBarHidden: Bool { true }
    override var prefersHomeIndicatorAutoHidden: Bool { true }
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { .bottom }
    override var supportedInterfaceOrientations: UIInterfaceOrientationMask { .portrait }

    override func loadView() {
        let cfg = WKWebViewConfiguration()
        cfg.setURLSchemeHandler(LocalSchemeHandler(), forURLScheme: LocalSchemeHandler.scheme)
        cfg.allowsInlineMediaPlayback = true
        cfg.mediaTypesRequiringUserActionForPlayback = []          // 배경음악·효과음
        cfg.websiteDataStore = .default()                           // 기록을 기기에 계속 남김

        let ucc = WKUserContentController()
        ucc.add(WeakHandler(self), name: "haptic")
        ucc.add(WeakHandler(self), name: "ready")
        ucc.add(WeakHandler(self), name: "gc")
        // 안드로이드 전용 다리(NativeHaptic·AppSafe)를 아이폰용으로 바꿔 끼운다. 게임 코드는 그대로 둔다.
        let shim = """
        window.__IOS=true;
        window.NativeHaptic={vibrate:function(p,a){try{webkit.messageHandlers.haptic.postMessage({p:String(p),a:a||160})}catch(e){}}};
        window.AppSafe={safe:function(){return (window.__iosSafe||'0,0')}};
        """
        ucc.addUserScript(WKUserScript(source: shim, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        // 앱처럼 보이게: 앱에 넣은 글꼴 사용, 두 번 탭·두 손가락 확대 막기, 글자 선택·길게 누르기 메뉴 막기 (입력칸은 제외)
        let look = """
        (function(){
          var l=document.createElement('link');l.rel='stylesheet';l.href='fonts/fonts.css';
          var st=document.createElement('style');
          st.textContent='html{-webkit-text-size-adjust:100%!important;text-size-adjust:100%!important}'
            +'html,body{touch-action:manipulation}'
            +'*{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}'
            +'input,textarea,select,[contenteditable],[contenteditable] *{-webkit-user-select:text;user-select:text;-webkit-touch-callout:default}'
            // 사파리(WebKit)는 줄바꿈 금지 칸이 붙어 있으면 그 사이에서도 줄을 바꾸지 않는다(크롬은 바꿈). 칸을 덩어리로 만들어 사이에서 줄이 바뀌게 한다
            +'span[style*="white-space:nowrap"],span[style*="white-space: nowrap"]{display:inline-block}'
            // 넓은 줄 하나 때문에 화면 전체가 옆으로 밀리거나 작게 줄어드는 것 방지
            +'html,body{max-width:100%;overflow-x:hidden}';
          var add=function(){var h=document.head||document.documentElement;h.appendChild(l);h.appendChild(st);};
          if(document.documentElement)add();else document.addEventListener('readystatechange',add,{once:true});
        })();
        """
        ucc.addUserScript(WKUserScript(source: look, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        let viewport = """
        (function(){var m=document.querySelector('meta[name=viewport]');
          if(!m){m=document.createElement('meta');m.name='viewport';document.head.appendChild(m);}
          m.content='width=device-width,initial-scale=1,maximum-scale=1,minimum-scale=1,user-scalable=no,shrink-to-fit=no,viewport-fit=cover';})();
        """
        ucc.addUserScript(WKUserScript(source: viewport, injectionTime: .atDocumentEnd, forMainFrameOnly: true))
        // 🏆 랭킹 화면 위쪽에 Game Center 버튼 (로그인되면 보임)
        let gcButton = """
        (function(){var h=document.querySelector('#rankScreen .sheet-head');if(!h||document.getElementById('gcBtn'))return;
          var b=document.createElement('button');b.type='button';b.id='gcBtn';b.className='ghost';b.hidden=true;
          b.textContent='Game Center';b.style.marginLeft='auto';b.style.marginRight='8px';
          b.addEventListener('click',function(){try{webkit.messageHandlers.gc.postMessage('show')}catch(e){}});
          h.insertBefore(b,document.getElementById('rankClose'));})();
        """
        ucc.addUserScript(WKUserScript(source: gcButton, injectionTime: .atDocumentEnd, forMainFrameOnly: true))
        cfg.userContentController = ucc

        webView = WKWebView(frame: .zero, configuration: cfg)
        webView.navigationDelegate = self
        webView.uiDelegate = self
        webView.isOpaque = false
        webView.backgroundColor = UIColor(named: "LaunchBg")
        webView.scrollView.backgroundColor = UIColor(named: "LaunchBg")
        webView.scrollView.contentInsetAdjustmentBehavior = .never   // 노치·홈 바 여백은 게임이 직접 계산
        webView.scrollView.bounces = false
        webView.scrollView.isScrollEnabled = false
        webView.allowsBackForwardNavigationGestures = false
        webView.allowsLinkPreview = false
        webView.alpha = 0                                           // 첫 그림이 끝나면 보여 줌 (흰 화면 번쩍임 방지)
        if #available(iOS 16.4, *) { webView.isInspectable = true }  // 맥 사파리로 디버깅 가능
        webView.scrollView.minimumZoomScale = 1
        webView.scrollView.maximumZoomScale = 1
        webView.scrollView.pinchGestureRecognizer?.isEnabled = false
        view = webView
    }

    override func viewDidLoad() {
        super.viewDidLoad()
        // 글꼴은 앱 안에 넣었으므로 Google Fonts 요청은 막는다 (느린 망·오프라인에서 다른 글꼴로 바뀌어 글자가 넘치는 것 방지)
        let rules = #"[{"trigger":{"url-filter":"^https?://fonts\\.googleapis\\.com/"},"action":{"type":"block"}},{"trigger":{"url-filter":"^https?://fonts\\.gstatic\\.com/"},"action":{"type":"block"}}]"#
        WKContentRuleListStore.default()?.compileContentRuleList(forIdentifier: "block-google-fonts", encodedContentRuleList: rules) { [weak self] list, _ in
            guard let self = self else { return }
            if let list = list { self.webView.configuration.userContentController.add(list) }
            self.webView.load(URLRequest(url: URL(string: "\(LocalSchemeHandler.scheme)://localhost/index.html")!))
        }
        DispatchQueue.main.asyncAfter(deadline: .now() + 4) { [weak self] in self?.reveal() }   // 안전장치

        // Game Center: 로그인 → 랭킹 버튼 보이기, 기록은 30초마다·앱을 나갈 때 올림
        GameCenter.shared.onReadyChange = { [weak self] ok in
            self?.webView.evaluateJavaScript("var b=document.getElementById('gcBtn');if(b)b.hidden=\(!ok);", completionHandler: nil)
            if ok { self?.syncGameCenter() }
        }
        gcTimer = Timer.scheduledTimer(withTimeInterval: 30, repeats: true) { [weak self] _ in self?.syncGameCenter() }
        NotificationCenter.default.addObserver(self, selector: #selector(syncGameCenter),
                                               name: UIApplication.willResignActiveNotification, object: nil)
    }

    private var gcTimer: Timer?
    private var gcStarted = false

    override func viewDidAppear(_ animated: Bool) {
        super.viewDidAppear(animated)
        if !gcStarted { gcStarted = true; GameCenter.shared.authenticate(presentingFrom: self) }
    }

    /// 게임 저장 기록(save)에서 누적 점수·최대어·도감 수를 읽어 Game Center에 올린다
    @objc private func syncGameCenter() {
        guard GameCenter.shared.isReady else { return }
        let js = "(function(){try{var d=save.dex||{},b=0,n=0;for(var k in d){if(!d[k])continue;n++;if((d[k].best||0)>b)b=d[k].best}"
               + "return JSON.stringify({p:Math.floor(save.pts||0),b:Math.round(b*100),n:n})}catch(e){return ''}})()"
        webView.evaluateJavaScript(js) { result, _ in
            guard let text = result as? String, let data = text.data(using: .utf8),
                  let v = try? JSONSerialization.jsonObject(with: data) as? [String: Int] else { return }
            GameCenter.shared.submit(score: v["p"] ?? 0, bigFishCenti: v["b"] ?? 0, dexCount: v["n"] ?? 0)
        }
    }

    override func viewSafeAreaInsetsDidChange() {
        super.viewSafeAreaInsetsDidChange()
        pushSafeArea()
    }

    /// 노치(다이내믹 아일랜드)·홈 바 높이를 게임의 --sat/--sab 로 알려 준다
    private func pushSafeArea() {
        let t = Int(view.safeAreaInsets.top.rounded()), b = Int(view.safeAreaInsets.bottom.rounded())
        webView?.evaluateJavaScript("window.__iosSafe='\(t),\(b)';window.__setSafe&&__setSafe(\(t),\(b))", completionHandler: nil)
    }

    private func reveal() {
        guard !shown else { return }
        shown = true
        UIView.animate(withDuration: 0.18) { self.webView.alpha = 1 }
    }

    // MARK: WKNavigationDelegate
    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        pushSafeArea()
        webView.evaluateJavaScript("requestAnimationFrame(function(){requestAnimationFrame(function(){try{webkit.messageHandlers.ready.postMessage(1)}catch(e){}})})", completionHandler: nil)
    }

    /// 앱 주소 밖(개인정보처리방침, Open-Meteo 출처 등)은 사파리로 연다
    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction,
                 decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        guard let url = action.request.url else { return decisionHandler(.cancel) }
        if url.scheme == LocalSchemeHandler.scheme || url.scheme == "about" || url.scheme == "blob" || url.scheme == "data" {
            return decisionHandler(.allow)
        }
        if action.navigationType == .linkActivated || action.targetFrame == nil {
            UIApplication.shared.open(url)
            return decisionHandler(.cancel)
        }
        decisionHandler(.allow)   // fetch·이미지 등 일반 요청
    }

    /// 웹 콘텐츠가 메모리 부족으로 종료되면 다시 불러온다
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        webView.reload()
    }

    // MARK: WKUIDelegate — target=_blank 링크
    func webView(_ webView: WKWebView, createWebViewWith configuration: WKWebViewConfiguration,
                 for navigationAction: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
        if let url = navigationAction.request.url { UIApplication.shared.open(url) }
        return nil
    }

    // MARK: JS → 앱
    func userContentController(_ ucc: WKUserContentController, didReceive message: WKScriptMessage) {
        switch message.name {
        case "ready":
            reveal()
            webView.evaluateJavaScript("var b=document.getElementById('gcBtn');if(b)b.hidden=\(!GameCenter.shared.isReady);", completionHandler: nil)
        case "gc":
            GameCenter.shared.showLeaderboards(from: self)
        case "haptic":
            // 안드로이드는 진동 길이·세기를 받는다. 아이폰은 세기만 써서 가볍게/세게 톡 친다.
            let d = message.body as? [String: Any]
            let amp = (d?["a"] as? NSNumber)?.doubleValue ?? 160
            let intensity = CGFloat(max(0.25, min(1.0, amp / 255.0)))
            haptic.impactOccurred(intensity: intensity)
        default:
            break
        }
    }
}

/// WKUserContentController 가 컨트롤러를 붙잡아 메모리가 새지 않게 하는 얇은 래퍼
private final class WeakHandler: NSObject, WKScriptMessageHandler {
    weak var target: WKScriptMessageHandler?
    init(_ t: WKScriptMessageHandler) { target = t }
    func userContentController(_ c: WKUserContentController, didReceive m: WKScriptMessage) {
        target?.userContentController(c, didReceive: m)
    }
}
