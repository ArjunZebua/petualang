package com.arjunzebua.latifah;

import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;

final class BackHelper {
    static void register(final MainActivity a) {
        a.getOnBackInvokedDispatcher().registerOnBackInvokedCallback(
            OnBackInvokedDispatcher.PRIORITY_DEFAULT,
            new OnBackInvokedCallback() {
                public void onBackInvoked() { a.goBack(); }
            });
    }
}
