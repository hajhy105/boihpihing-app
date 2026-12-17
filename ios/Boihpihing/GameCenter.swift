import UIKit
import GameKit

/// Game Center 연결: 로그인, 리더보드 기록 올리기, 리더보드 화면 열기.
/// 게임 코드(index.html)는 그대로 두고, 앱이 게임의 저장 기록(save)을 읽어서 올린다.
final class GameCenter: NSObject, GKGameCenterControllerDelegate {
    static let shared = GameCenter()

    /// App Store Connect › Game Center 에 같은 ID로 만든 리더보드
    enum Board {
        static let score = "boihpihing.score"      // 누적 점수 (정수)
        static let bigFish = "boihpihing.bigfish"  // 최대어 무게 (kg × 100, 소수 둘째 자리 고정소수점)
        static let dex = "boihpihing.dex"          // 잡아 본 어종 수 (정수)
    }

    private(set) var isReady = false
    var onReadyChange: ((Bool) -> Void)?

    private let lastKey = "gc.lastSubmitted"
    private var lastSubmitted: [String: Int] {
        get { UserDefaults.standard.dictionary(forKey: lastKey) as? [String: Int] ?? [:] }
        set { UserDefaults.standard.set(newValue, forKey: lastKey) }
    }

    /// 앱을 켤 때 한 번 부른다. 로그인이 필요하면 iOS가 띄우는 화면을 보여 준다.
    func authenticate(presentingFrom vc: UIViewController) {
        GKLocalPlayer.local.authenticateHandler = { [weak self, weak vc] loginVC, _ in
            guard let self = self else { return }
            if let loginVC = loginVC, let vc = vc, vc.presentedViewController == nil {
                vc.present(loginVC, animated: true)
                return
            }
            self.isReady = GKLocalPlayer.local.isAuthenticated
            GKAccessPoint.shared.isActive = false        // 게임 화면 위에 떠 있는 버튼은 쓰지 않음 (랭킹 화면의 버튼으로 연다)
            self.onReadyChange?(self.isReady)
        }
    }

    /// 바뀐 기록만 올린다. 리더보드는 가장 좋은 기록을 남기므로 같은 값을 다시 보낼 필요가 없다.
    func submit(score: Int, bigFishCenti: Int, dexCount: Int) {
        guard isReady else { return }
        let values = [Board.score: score, Board.bigFish: bigFishCenti, Board.dex: dexCount]
        let last = lastSubmitted
        for (id, value) in values where value > 0 && value != last[id] {
            GKLeaderboard.submitScore(value, context: 0, player: GKLocalPlayer.local,
                                      leaderboardIDs: [id]) { [weak self] error in
                guard error == nil, let self = self else { return }
                DispatchQueue.main.async {
                    var updated = self.lastSubmitted
                    updated[id] = value
                    self.lastSubmitted = updated
                }
            }
        }
    }

    /// Game Center 리더보드 화면
    func showLeaderboards(from vc: UIViewController) {
        guard isReady else { return }
        let gc = GKGameCenterViewController(state: .leaderboards)
        gc.gameCenterDelegate = self
        vc.present(gc, animated: true)
    }

    func gameCenterViewControllerDidFinish(_ gameCenterViewController: GKGameCenterViewController) {
        gameCenterViewController.dismiss(animated: true)
    }
}
