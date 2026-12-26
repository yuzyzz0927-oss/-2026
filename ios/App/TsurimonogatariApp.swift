import SwiftUI

@main
struct TsurimonogatariApp: App {
    var body: some Scene {
        WindowGroup {
            GameView()
                .ignoresSafeArea()
                .background(Color("LaunchBackground").ignoresSafeArea())
                .statusBarHidden()
                .persistentSystemOverlays(.hidden)
                // 川へのフリックが、画面のはしの iOS の操作に取られないように
                .defersSystemGestures(on: .all)
        }
    }
}
