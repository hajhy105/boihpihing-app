package com.boihpihing.app;

import android.app.Activity;

import com.google.android.play.core.appupdate.AppUpdateManager;
import com.google.android.play.core.appupdate.AppUpdateManagerFactory;
import com.google.android.play.core.appupdate.AppUpdateOptions;
import com.google.android.play.core.install.model.AppUpdateType;
import com.google.android.play.core.install.model.UpdateAvailability;

/**
 * 구글 플레이 인앱 업데이트(즉시 업데이트).
 * 플레이 스토어에 새 버전이 있으면 게임을 켤 때 구글 업데이트 화면을 띄운다.
 * 사용자가 "나중에"를 누르면 이번 실행 동안은 다시 묻지 않는다.
 * 플레이에서 설치한 앱에서만 동작한다(APK 직접 설치는 조용히 무시).
 */
final class Updater {
    private static final int RC = 7301;
    private static boolean asked = false;

    private Updater() {}

    static void check(Activity a) {
        try {
            final AppUpdateManager m = AppUpdateManagerFactory.create(a);
            m.getAppUpdateInfo().addOnSuccessListener(info -> {
                try {
                    int av = info.updateAvailability();
                    AppUpdateOptions opt = AppUpdateOptions.newBuilder(AppUpdateType.IMMEDIATE).build();
                    if (av == UpdateAvailability.DEVELOPER_TRIGGERED_UPDATE_IN_PROGRESS) {
                        // 업데이트 도중 앱을 나갔다 돌아온 경우: 이어서 진행
                        m.startUpdateFlowForResult(info, a, opt, RC);
                        return;
                    }
                    if (asked) return;
                    if (av == UpdateAvailability.UPDATE_AVAILABLE && info.isUpdateTypeAllowed(AppUpdateType.IMMEDIATE)) {
                        asked = true;
                        m.startUpdateFlowForResult(info, a, opt, RC);
                    }
                } catch (Exception ignored) { }
            });
        } catch (Exception ignored) { }
    }
}
