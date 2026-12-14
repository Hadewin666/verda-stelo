package io.github.hadewin666.verdastelo;

import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Build;

import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.Date;
import java.util.Locale;

/**
 * Taegliche Erinnerung: Zur eingestellten Uhrzeit kommt eine Benachrichtigung,
 * aber nur, wenn das Tagesziel an diesem Tag noch nicht erreicht wurde.
 */
final class Reminders {

    static final String ACTION_REMIND = "io.github.hadewin666.verdastelo.REMIND";

    private static final String PREFS = "reminder";
    private static final String KEY_ENABLED = "enabled";
    private static final String KEY_HOUR = "hour";
    private static final String KEY_MINUTE = "minute";
    private static final String KEY_GOAL_DAY = "goalDay";
    private static final String CHANNEL_ID = "daily_reminder";
    private static final int NOTIFICATION_ID = 1;
    private static final int DEFAULT_HOUR = 19;

    private Reminders() {
    }

    private static SharedPreferences prefs(Context context) {
        return context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    }

    static boolean isEnabled(Context context) {
        return prefs(context).getBoolean(KEY_ENABLED, false);
    }

    static int hour(Context context) {
        return prefs(context).getInt(KEY_HOUR, DEFAULT_HOUR);
    }

    static int minute(Context context) {
        return prefs(context).getInt(KEY_MINUTE, 0);
    }

    static boolean notificationsAllowed(Context context) {
        NotificationManager manager = context.getSystemService(NotificationManager.class);
        return manager == null || manager.areNotificationsEnabled();
    }

    static void configure(Context context, boolean enabled, int hour, int minute) {
        prefs(context).edit()
                .putBoolean(KEY_ENABLED, enabled)
                .putInt(KEY_HOUR, clamp(hour, 0, 23))
                .putInt(KEY_MINUTE, clamp(minute, 0, 59))
                .apply();
        schedule(context);
    }

    /** Wird nach jeder Lektion aufgerufen (ueber /api/geuebt aus der Web-App). */
    static void onProgress(Context context, String day, int today, int goal) {
        if (day == null || goal <= 0 || today < goal) {
            return;
        }
        prefs(context).edit().putString(KEY_GOAL_DAY, day).apply();
        NotificationManager manager = context.getSystemService(NotificationManager.class);
        if (manager != null && day.equals(today())) {
            manager.cancel(NOTIFICATION_ID);
        }
    }

    static String today() {
        return new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(new Date());
    }

    /** Plant den naechsten Termin (heute oder morgen zur eingestellten Uhrzeit). */
    static void schedule(Context context) {
        AlarmManager alarms = context.getSystemService(AlarmManager.class);
        if (alarms == null) {
            return;
        }
        PendingIntent pending = alarmIntent(context);
        alarms.cancel(pending);
        if (!isEnabled(context)) {
            return;
        }
        Calendar next = Calendar.getInstance();
        next.set(Calendar.HOUR_OF_DAY, hour(context));
        next.set(Calendar.MINUTE, minute(context));
        next.set(Calendar.SECOND, 0);
        next.set(Calendar.MILLISECOND, 0);
        if (next.getTimeInMillis() <= System.currentTimeMillis() + 1000) {
            next.add(Calendar.DAY_OF_MONTH, 1);
        }
        // Ungenauer Wecker genuegt; braucht keine Sonderberechtigung
        alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, next.getTimeInMillis(), pending);
    }

    private static PendingIntent alarmIntent(Context context) {
        Intent intent = new Intent(context, ReminderReceiver.class).setAction(ACTION_REMIND);
        return PendingIntent.getBroadcast(context, 1, intent,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }

    static void showIfNeeded(Context context) {
        if (!isEnabled(context) || today().equals(prefs(context).getString(KEY_GOAL_DAY, ""))) {
            return;
        }
        NotificationManager manager = context.getSystemService(NotificationManager.class);
        if (manager == null) {
            return;
        }
        if (Build.VERSION.SDK_INT >= 26) {
            NotificationChannel channel = new NotificationChannel(
                    CHANNEL_ID,
                    context.getString(R.string.reminder_channel),
                    NotificationManager.IMPORTANCE_DEFAULT);
            manager.createNotificationChannel(channel);
        }

        Intent open = new Intent(context, MainActivity.class)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP);
        PendingIntent content = PendingIntent.getActivity(context, 2, open,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);

        String text = context.getString(R.string.reminder_text);
        Notification.Builder builder = Build.VERSION.SDK_INT >= 26
                ? new Notification.Builder(context, CHANNEL_ID)
                : legacyBuilder(context);
        builder.setSmallIcon(R.drawable.ic_stat_star)
                .setContentTitle(context.getString(R.string.reminder_title))
                .setContentText(text)
                .setStyle(new Notification.BigTextStyle().bigText(text))
                .setColor(0xFF2FA84F)
                .setContentIntent(content)
                .setAutoCancel(true);
        try {
            manager.notify(NOTIFICATION_ID, builder.build());
        } catch (SecurityException noPermission) {
            // Benachrichtigungen nicht erlaubt
        }
    }

    @SuppressWarnings("deprecation")
    private static Notification.Builder legacyBuilder(Context context) {
        return new Notification.Builder(context);
    }

    private static int clamp(int value, int min, int max) {
        return Math.max(min, Math.min(max, value));
    }
}
