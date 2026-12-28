package io.github.hadewin666.verdastelo;

import android.Manifest;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.res.Configuration;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.Window;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import java.io.IOException;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.RejectedExecutionException;

import org.json.JSONObject;

/**
 * Zeigt die Lern-App in einer WebView. Alle Inhalte (Kurs, Audio, Bilder)
 * stecken in der APK und werden ueber {@link AssetServer} ausgeliefert,
 * es werden keine Daten aus dem Internet geladen.
 */
public class MainActivity extends Activity {

    static final String HOST = "appassets.androidplatform.net";
    static final String ORIGIN = "https://" + HOST;
    static final String START_PATH = "/course/esperanto-de/";

    private static final int REQUEST_NOTIFICATIONS = 42;
    private static final int REQUEST_SAVE = 43;
    private static final int REQUEST_OPEN = 44;
    private static final String STATE_SAVE = "zuSpeichern";

    // Lernstand, der auf den gewaehlten Speicherort wartet
    private String pendingSave;
    // Antwort an das Dateifeld der Web-App ("Lernstand laden")
    private ValueCallback<Uri[]> pendingOpen;

    private WebView webView;

    // Nacheinander und nicht im Hauptthread: Alivo muss dafuer evtl. erst starten
    private final ExecutorService exchangeThread = Executors.newSingleThreadExecutor();

    // Farben wie in der Web-App (hell / dunkel)
    private static final int BAR_LIGHT = 0xFF1F7A3F;
    private static final int BG_LIGHT = 0xFFEEF3EC;
    private static final int BAR_DARK = 0xFF132019;
    private static final int BG_DARK = 0xFF0E1511;

    boolean isSystemDark() {
        int mode = getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK;
        return mode == Configuration.UI_MODE_NIGHT_YES;
    }

    void applySystemBars(boolean dark) {
        Window window = getWindow();
        window.setStatusBarColor(dark ? BAR_DARK : BAR_LIGHT);
        window.setNavigationBarColor(dark ? BG_DARK : BG_LIGHT);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            View decor = window.getDecorView();
            int flags = decor.getSystemUiVisibility();
            // helle Navigationsleiste braucht dunkle Symbole
            flags = dark
                    ? flags & ~View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR
                    : flags | View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
            decor.setSystemUiVisibility(flags);
        }
        if (webView != null) {
            webView.setBackgroundColor(dark ? BG_DARK : BG_LIGHT);
        }
    }

    @Override
    public void onConfigurationChanged(Configuration newConfig) {
        super.onConfigurationChanged(newConfig);
        // Dunkelmodus des Handys geaendert: die Web-App fragt neu nach (Einstellung "Automatisch")
        if (webView != null) {
            webView.evaluateJavascript(
                    "window.dispatchEvent(new Event('verdastelo-systemtheme'))", null);
        }
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        final AssetServer assetServer = new AssetServer(this);
        // Erinnerung neu planen, falls das System den Wecker verworfen hat
        Reminders.schedule(this);

        webView = new WebView(this);
        setContentView(webView);
        applySystemBars(isSystemDark());

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setSupportZoom(false);

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return assetServer.handle(request.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (HOST.equals(uri.getHost())) {
                    return false;
                }
                // Externe Links (z. B. Quellcode) im Browser oeffnen
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, uri));
                } catch (Exception ignored) {
                    // kein Browser installiert
                }
                return true;
            }
        });
        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback,
                    FileChooserParams params) {
                finishOpen(null);
                pendingOpen = callback;
                // Alle Dateien zeigen: manche Dateimanager kennen den Typ JSON nicht
                Intent intent = new Intent(Intent.ACTION_OPEN_DOCUMENT)
                        .addCategory(Intent.CATEGORY_OPENABLE)
                        .setType("*/*");
                try {
                    startActivityForResult(intent, REQUEST_OPEN);
                } catch (ActivityNotFoundException e) {
                    finishOpen(null);
                    toast("Keine App zum Auswählen von Dateien gefunden");
                }
                return true;
            }
        });
        webView.addJavascriptInterface(new AppBridge(this), "VerdaStelo");

        if (savedInstanceState != null) {
            pendingSave = savedInstanceState.getString(STATE_SAVE);
            webView.restoreState(savedInstanceState);
        } else {
            webView.loadUrl(ORIGIN + START_PATH);
        }
    }

    /** Schickt die Woerter an Alivo und meldet die Antwort der Web-App. */
    void exchangeWords(final String words) {
        try {
            exchangeThread.execute(new Runnable() {
                @Override
                public void run() {
                    final String answer = WordExchange.exchange(getApplicationContext(), words);
                    if (answer != null) {
                        runOnUiThread(new Runnable() {
                            @Override
                            public void run() {
                                deliverWords(answer);
                            }
                        });
                    }
                }
            });
        } catch (RejectedExecutionException e) {
            // App wird gerade beendet
        }
    }

    private void deliverWords(String answer) {
        if (webView != null && !isDestroyed()) {
            // JSONObject.quote macht aus dem Text ein sicheres JavaScript-Literal
            webView.evaluateJavascript(
                    "window.dispatchEvent(new CustomEvent('verdastelo-alivo',{detail:"
                            + JSONObject.quote(answer) + "}))", null);
        }
    }

    /** Oeffnet den Systemdialog "Speichern unter" fuer den Lernstand. */
    void saveFile(String name, String content) {
        pendingSave = content;
        Intent intent = new Intent(Intent.ACTION_CREATE_DOCUMENT)
                .addCategory(Intent.CATEGORY_OPENABLE)
                .setType("application/json")
                .putExtra(Intent.EXTRA_TITLE, name);
        try {
            startActivityForResult(intent, REQUEST_SAVE);
        } catch (ActivityNotFoundException e) {
            pendingSave = null;
            toast("Keine App zum Speichern von Dateien gefunden");
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        Uri uri = resultCode == RESULT_OK && data != null ? data.getData() : null;
        if (requestCode == REQUEST_OPEN) {
            finishOpen(uri);
        } else if (requestCode == REQUEST_SAVE) {
            String content = pendingSave;
            pendingSave = null;
            if (uri != null && content != null) {
                writeFile(uri, content);
            }
        }
    }

    private void writeFile(Uri uri, String content) {
        // "wt": eine vorhandene, laengere Datei wird vollstaendig ersetzt
        try (OutputStream out = getContentResolver().openOutputStream(uri, "wt")) {
            if (out == null) {
                throw new IOException("kein Zugriff");
            }
            out.write(content.getBytes(StandardCharsets.UTF_8));
            toast("Lernstand gesichert");
        } catch (IOException | SecurityException e) {
            toast("Sichern hat nicht geklappt");
        }
    }

    /** Das Dateifeld braucht immer eine Antwort, sonst reagiert es nicht mehr. */
    private void finishOpen(Uri uri) {
        if (pendingOpen != null) {
            pendingOpen.onReceiveValue(uri == null ? null : new Uri[] {uri});
            pendingOpen = null;
        }
    }

    private void toast(String text) {
        Toast.makeText(this, text, Toast.LENGTH_LONG).show();
    }

    /** Fragt ab Android 13 nach der Erlaubnis fuer Benachrichtigungen. */
    void requestNotificationPermissionIfNeeded() {
        if (Build.VERSION.SDK_INT >= 33
                && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS)
                        != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[] {Manifest.permission.POST_NOTIFICATIONS}, REQUEST_NOTIFICATIONS);
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        super.onSaveInstanceState(outState);
        webView.saveState(outState);
        outState.putString(STATE_SAVE, pendingSave);
    }

    @Override
    protected void onResume() {
        super.onResume();
        webView.onResume();
    }

    @Override
    protected void onPause() {
        webView.onPause();
        super.onPause();
    }

    @Override
    protected void onDestroy() {
        exchangeThread.shutdown();
        if (webView != null) {
            webView.destroy();
        }
        super.onDestroy();
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) {
            webView.goBack();
        } else {
            super.onBackPressed();
        }
    }
}
