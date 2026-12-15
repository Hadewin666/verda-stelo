package io.github.hadewin666.verdastelo;

import android.content.Context;
import android.content.res.AssetManager;
import android.net.Uri;
import android.webkit.WebResourceResponse;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

/**
 * Liefert die gebaute Web-App aus dem Ordner assets/www aus, als waere sie
 * eine Webseite unter https://appassets.androidplatform.net/.
 */
final class AssetServer {

    private static final String ROOT = "www";
    private static final String APP_SHELL = "/service-worker-index.html";
    private static final Map<String, String> MIME = new HashMap<>();

    static {
        MIME.put("html", "text/html");
        MIME.put("js", "application/javascript");
        MIME.put("mjs", "application/javascript");
        MIME.put("css", "text/css");
        MIME.put("json", "application/json");
        MIME.put("map", "application/json");
        MIME.put("svg", "image/svg+xml");
        MIME.put("png", "image/png");
        MIME.put("jpg", "image/jpeg");
        MIME.put("jpeg", "image/jpeg");
        MIME.put("webp", "image/webp");
        MIME.put("ico", "image/x-icon");
        MIME.put("mp3", "audio/mpeg");
        MIME.put("woff", "font/woff");
        MIME.put("woff2", "font/woff2");
        MIME.put("txt", "text/plain");
        MIME.put("md", "text/plain");
    }

    private final Context context;
    private final AssetManager assets;

    AssetServer(Context context) {
        this.context = context.getApplicationContext();
        this.assets = context.getAssets();
    }

    WebResourceResponse handle(Uri uri) {
        if (!MainActivity.HOST.equals(uri.getHost())) {
            // Die App laedt nichts aus dem Internet
            return empty(404, "Not Found");
        }

        String path = uri.getPath();
        if (path == null || path.isEmpty()) {
            path = "/";
        }

        if (path.startsWith("/api/")) {
            if (path.equals("/api/geuebt")) {
                Reminders.onProgress(
                        context,
                        uri.getQueryParameter("tag"),
                        parseInt(uri.getQueryParameter("heute")),
                        parseInt(uri.getQueryParameter("ziel")));
            }
            return empty(204, "No Content");
        }

        for (String candidate : candidates(path)) {
            try {
                InputStream in = assets.open(ROOT + candidate);
                String mime = mimeFor(candidate);
                boolean text = mime.startsWith("text/") || mime.contains("javascript")
                        || mime.contains("json") || mime.contains("svg");
                Map<String, String> headers = new HashMap<>();
                headers.put("Cache-Control", "no-cache");
                return new WebResourceResponse(mime, text ? "utf-8" : null, 200, "OK", headers, in);
            } catch (IOException notFound) {
                // naechsten Kandidaten probieren
            }
        }
        return empty(404, "Not Found");
    }

    /** Seiten liegen als ordner/index.html vor, unbekannte Routen bekommen die App-Shell. */
    private static String[] candidates(String path) {
        if (path.endsWith("/")) {
            return new String[] {path + "index.html", APP_SHELL};
        }
        String last = path.substring(path.lastIndexOf('/') + 1);
        if (last.contains(".")) {
            return new String[] {path};
        }
        return new String[] {path + "/index.html", APP_SHELL};
    }

    private static String mimeFor(String path) {
        String ext = path.substring(path.lastIndexOf('.') + 1).toLowerCase(Locale.ROOT);
        String mime = MIME.get(ext);
        return mime != null ? mime : "application/octet-stream";
    }

    private static int parseInt(String value) {
        try {
            return value == null ? 0 : Integer.parseInt(value);
        } catch (NumberFormatException e) {
            return 0;
        }
    }

    private static WebResourceResponse empty(int status, String reason) {
        return new WebResourceResponse("text/plain", "utf-8", status, reason,
                new HashMap<String, String>(), new ByteArrayInputStream(new byte[0]));
    }
}
