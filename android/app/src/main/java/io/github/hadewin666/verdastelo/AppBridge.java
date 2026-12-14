package io.github.hadewin666.verdastelo;

import android.webkit.JavascriptInterface;

import java.util.Locale;

/** Schnittstelle fuer die Web-App: window.VerdaStelo.getReminder() / setReminder(...) */
final class AppBridge {

    private final MainActivity activity;

    AppBridge(MainActivity activity) {
        this.activity = activity;
    }

    @JavascriptInterface
    public String getReminder() {
        return String.format(Locale.US,
                "{\"enabled\":%b,\"hour\":%d,\"minute\":%d,\"allowed\":%b}",
                Reminders.isEnabled(activity),
                Reminders.hour(activity),
                Reminders.minute(activity),
                Reminders.notificationsAllowed(activity));
    }

    @JavascriptInterface
    public void setReminder(boolean enabled, int hour, int minute) {
        Reminders.configure(activity, enabled, hour, minute);
        if (enabled) {
            activity.runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    activity.requestNotificationPermissionIfNeeded();
                }
            });
        }
    }
}
