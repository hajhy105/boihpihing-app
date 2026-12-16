import UIKit

/// 앱 시작점. iOS 26 이후로는 UIScene(장면) 방식이 필수라서 화면은 SceneDelegate 가 만든다.
/// (예전처럼 AppDelegate 에서 window 를 직접 만들면 최신 iOS·Xcode 조합에서 실행하자마자 튕길 수 있다)
@main
final class AppDelegate: UIResponder, UIApplicationDelegate {

    func application(_ application: UIApplication,
                     didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        true
    }

    func application(_ application: UIApplication,
                     configurationForConnecting connectingSceneSession: UISceneSession,
                     options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let cfg = UISceneConfiguration(name: "Default", sessionRole: connectingSceneSession.role)
        cfg.delegateClass = SceneDelegate.self
        return cfg
    }
}

final class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession,
               options connectionOptions: UIScene.ConnectionOptions) {
        guard let ws = scene as? UIWindowScene else { return }
        let w = UIWindow(windowScene: ws)
        w.backgroundColor = UIColor(named: "LaunchBg")
        w.rootViewController = GameViewController()
        w.makeKeyAndVisible()
        window = w
        UIApplication.shared.isIdleTimerDisabled = true   // 낚시 중 화면이 꺼지지 않게
    }

    func sceneDidBecomeActive(_ scene: UIScene) {
        UIApplication.shared.isIdleTimerDisabled = true
    }
}
