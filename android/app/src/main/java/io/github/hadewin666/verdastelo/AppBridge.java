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

    /** Ist das Handy gerade im Dunkelmodus? (fuer die Einstellung "Automatisch") */
    @JavascriptInterface
    public boolean isSystemDark() {
        return activity.isSystemDark();
    }

    /** Die Web-App meldet Hell/Dunkel, damit Status- und Navigationsleiste passen */
    @JavascriptInterface
    public void setDarkMode(final boolean dark) {
        activity.runOnUiThread(new Runnable() {
            @Override
            public void run() {
                activity.applySystemBars(dark);
            }
        });
    }

    /** Gelernte Woerter mit der App Alivo austauschen (Antwort kommt als Ereignis) */
    @JavascriptInterface
    public void exchangeWords(String words) {
        activity.exchangeWords(words);
    }

    /** Lernstand als Datei speichern, den Ort waehlt man im Systemdialog */
    @JavascriptInterface
    public void saveFile(final String name, final String content) {
        activity.runOnUiThread(new Runnable() {
            @Override
            public void run() {
                activity.saveFile(name, content);
            }
        });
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
