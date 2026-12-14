package com.boihpihing.app;

import android.app.Activity;
import android.util.DisplayMetrics;
import android.view.Gravity;
import android.view.View;
import android.webkit.JavascriptInterface;
import android.webkit.WebView;
import android.widget.FrameLayout;

import androidx.annotation.NonNull;

import com.google.android.gms.ads.AdError;
import com.google.android.gms.ads.AdRequest;
import com.google.android.gms.ads.AdSize;
import com.google.android.gms.ads.AdView;
import com.google.android.gms.ads.FullScreenContentCallback;
import com.google.android.gms.ads.LoadAdError;
import com.google.android.gms.ads.MobileAds;
import com.google.android.gms.ads.rewarded.RewardedAd;
import com.google.android.gms.ads.rewarded.RewardedAdLoadCallback;
import com.google.android.ump.ConsentInformation;
import com.google.android.ump.ConsentRequestParameters;
import com.google.android.ump.UserMessagingPlatform;

import java.util.concurrent.atomic.AtomicBoolean;

/**
 * 스토어 빌드 전용 광고(AdMob).
 * - 하단 배너: 메뉴·상점·도감 같은 화면에서만 보이고, 낚시 중에는 숨긴다(게임 쪽 JS가 setBanner로 요청).
 * - 보상형 광고: 플레이어가 버튼을 눌렀을 때만 보여 주고, 끝까지 보면 JS의 window.onAdReward(tag)를 부른다.
 * - 광고 단위 ID는 build.gradle의 buildConfigField(기본값: 구글 테스트 ID)에서 온다.
 */
final class Ads {
    private Ads() {}

    private static Activity act;
    private static WebView web;
    private static FrameLayout root;
    private static AdView banner;
    private static RewardedAd rewarded;
    private static boolean loadingRewarded;
    private static boolean wantBanner;
    private static ConsentInformation consent;
    private static final AtomicBoolean started = new AtomicBoolean(false);

    static void attach(Activity a, FrameLayout r, WebView w) {
        act = a; root = r; web = w;
        web.addJavascriptInterface(new Bridge(), "AndroidAds");
        // 동의(UMP): 유럽 등 필요한 지역에서는 동의 창을 먼저 띄우고, 광고 요청이 가능할 때만 SDK를 시작한다.
        consent = UserMessagingPlatform.getConsentInformation(a);
        consent.requestConsentInfoUpdate(a, new ConsentRequestParameters.Builder().build(),
                () -> UserMessagingPlatform.loadAndShowConsentFormIfRequired(a, err -> { if (consent.canRequestAds()) start(); }),
                err -> { if (consent.canRequestAds()) start(); });
        if (consent.canRequestAds()) start();
    }

    private static void start() {
        if (!started.compareAndSet(false, true)) return;
        new Thread(() -> MobileAds.initialize(act, status -> act.runOnUiThread(() -> {
            makeBanner();
            loadRewarded();
            notifyJs("window.onAdsReady && window.onAdsReady()");
        }))).start();
    }

    private static void makeBanner() {
        if (banner != null) return;
        banner = new AdView(act);
        banner.setAdUnitId(BuildConfig.AD_BANNER);
        DisplayMetrics dm = act.getResources().getDisplayMetrics();
        int widthDp = (int) (dm.widthPixels / dm.density);
        banner.setAdSize(AdSize.getCurrentOrientationAnchoredAdaptiveBannerAdSize(act, widthDp));
        FrameLayout.LayoutParams lp = new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.WRAP_CONTENT, FrameLayout.LayoutParams.WRAP_CONTENT, Gravity.BOTTOM | Gravity.CENTER_HORIZONTAL);
        root.addView(banner, lp);
        banner.setVisibility(wantBanner ? View.VISIBLE : View.GONE);
        // 배너가 게임 화면을 가리지 않도록, 배너 높이만큼 게임(WebView) 아래를 비워 둠
        banner.addOnLayoutChangeListener((v, l, t, r, b, ol, ot, orr, ob) -> fitWeb());
        banner.loadAd(new AdRequest.Builder().build());
    }

    /**
     * 배너 높이(dp)를 게임(JS)에 알려 줌 → 게임이 메뉴·상점·창들을 그만큼 위로 올려서 배너와 겹치지 않게 한다.
     * (예전처럼 WebView 자체를 줄이지 않음: 게임 쪽에서 브라우저로 똑같이 시험할 수 있게)
     */
    private static volatile int lastAdH = -1;
    private static void fitWeb() {
        if (web == null) return;
        if (web.getLayoutParams() instanceof FrameLayout.LayoutParams) {
            FrameLayout.LayoutParams p = (FrameLayout.LayoutParams) web.getLayoutParams();
            if (p.bottomMargin != 0) { p.bottomMargin = 0; web.setLayoutParams(p); }
        }
        float d = act.getResources().getDisplayMetrics().density;
        int h = (banner != null && banner.getVisibility() == View.VISIBLE) ? Math.round(banner.getHeight() / d) : 0;
        if (h != lastAdH) { lastAdH = h; notifyJs("window.__adH&&window.__adH(" + h + ")"); }
    }

    private static void loadRewarded() {
        if (rewarded != null || loadingRewarded) return;
        loadingRewarded = true;
        RewardedAd.load(act, BuildConfig.AD_REWARDED, new AdRequest.Builder().build(), new RewardedAdLoadCallback() {
            @Override public void onAdLoaded(@NonNull RewardedAd ad) { rewarded = ad; loadingRewarded = false; }
            @Override public void onAdFailedToLoad(@NonNull LoadAdError e) { rewarded = null; loadingRewarded = false; }
        });
    }

    private static void notifyJs(String js) {
        if (web != null) web.post(() -> web.evaluateJavascript(js, null));
    }

    static void onResume() { if (banner != null) banner.resume(); }
    static void onPause() { if (banner != null) banner.pause(); }
    static void destroy() { if (banner != null) { banner.destroy(); banner = null; } }
    /** 접기·펴기로 화면 폭이 바뀌면 배너를 새 폭에 맞게 다시 만든다 */
    static void onConfig() {
        if (act == null || banner == null) return;
        try {
            root.removeView(banner);
            banner.destroy();
        } catch (Exception ignored) {}
        banner = null;
        lastAdH = -1;
        makeBanner();
    }

    /** 게임(JS)에서 부르는 함수들: window.AndroidAds.xxx() */
    static final class Bridge {
        @JavascriptInterface public boolean isAvailable() { return true; }
        @JavascriptInterface public boolean rewardedReady() { return rewarded != null; }

        /** 지금 배너 높이(dp). 안 보이면 0 */
        @JavascriptInterface public int bannerH() { return Math.max(0, lastAdH); }
        @JavascriptInterface public void setBanner(boolean show) {
            act.runOnUiThread(() -> { wantBanner = show; if (banner != null) banner.setVisibility(show ? View.VISIBLE : View.GONE); fitWeb(); });
        }

        @JavascriptInterface public void showRewarded(String tag) {
            act.runOnUiThread(() -> {
                if (rewarded == null) { loadRewarded(); notifyJs("window.onAdFail && window.onAdFail(" + q(tag) + ")"); return; }
                final boolean[] earned = {false};
                RewardedAd ad = rewarded; rewarded = null;
                ad.setFullScreenContentCallback(new FullScreenContentCallback() {
                    @Override public void onAdDismissedFullScreenContent() {
                        notifyJs(earned[0] ? "window.onAdReward && window.onAdReward(" + q(tag) + ")" : "window.onAdFail && window.onAdFail(" + q(tag) + ")");
                        loadRewarded();
                    }
                    @Override public void onAdFailedToShowFullScreenContent(@NonNull AdError e) {
                        notifyJs("window.onAdFail && window.onAdFail(" + q(tag) + ")");
                        loadRewarded();
                    }
                });
                ad.show(act, item -> earned[0] = true);
            });
        }

        @JavascriptInterface public boolean privacyOptionsRequired() {
            return consent != null && consent.getPrivacyOptionsRequirementStatus() == ConsentInformation.PrivacyOptionsRequirementStatus.REQUIRED;
        }

        @JavascriptInterface public void showPrivacyOptions() {
            act.runOnUiThread(() -> UserMessagingPlatform.showPrivacyOptionsForm(act, err -> {}));
        }

        private static String q(String s) { return "'" + (s == null ? "" : s.replace("\\", "").replace("'", "")) + "'"; }
    }
}
