package io.github.hadewin666.verdastelo;

import android.content.Context;
import android.net.Uri;
import android.os.Bundle;

/**
 * Tauscht gelernte Woerter mit der App Alivo auf demselben Geraet aus.
 * Beide Seiten schicken ihre Liste als JSON-Text, nichts verlaesst das Handy.
 */
final class WordExchange {

    static final Uri ALIVO = Uri.parse("content://io.github.hadewin666.alivo.woerter");
    private static final String METHOD = "tausche";
    private static final String KEY = "woerter";

    private WordExchange() {
    }

    /** Liefert die Woerter aus Alivo oder null, wenn Alivo fehlt oder zu alt ist. */
    static String exchange(Context context, String words) {
        Bundle extras = new Bundle();
        extras.putString(KEY, words);
        try {
            Bundle answer = context.getContentResolver().call(ALIVO, METHOD, null, extras);
            return answer == null ? null : answer.getString(KEY);
        } catch (RuntimeException e) {
            // nicht installiert, kein Zugriff oder Fehler auf der anderen Seite
            return null;
        }
    }
}
