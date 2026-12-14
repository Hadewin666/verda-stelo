package io.github.hadewin666.verdastelo;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/** Wird vom Wecker, nach dem Neustart und nach App-Updates aufgerufen. */
public class ReminderReceiver extends BroadcastReceiver {

    @Override
    public void onReceive(Context context, Intent intent) {
        String action = intent == null ? null : intent.getAction();
        if (Reminders.ACTION_REMIND.equals(action)) {
            Reminders.showIfNeeded(context);
        }
        // In jedem Fall den naechsten Termin planen
        Reminders.schedule(context);
    }
}
