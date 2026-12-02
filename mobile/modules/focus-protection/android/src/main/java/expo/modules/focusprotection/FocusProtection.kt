package expo.modules.focusprotection

import android.app.Activity
import android.app.ActivityManager
import android.app.AlarmManager
import android.app.AutomaticZenRule
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.admin.DevicePolicyManager
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.service.notification.Condition
import android.service.notification.ZenPolicy
import android.util.Log
import java.lang.ref.WeakReference

internal class FocusProtection(context: Context, activity: Activity? = null) {
  private val app = context.applicationContext
  private val prefs = app.getSharedPreferences("focus-protection", Context.MODE_PRIVATE)
  private val notifications = app.getSystemService(NotificationManager::class.java)
  private val activityManager = app.getSystemService(ActivityManager::class.java)
  private val alarms = app.getSystemService(AlarmManager::class.java)
  private val conditionId = Uri.parse("condition://${app.packageName}/coffee-break-focus")
  private val configuration = app.packageManager.getLaunchIntentForPackage(app.packageName)?.component

  init {
    if (activity != null && !activity.isFinishing) lastActivity = WeakReference(activity)
  }

  fun start(id: Int, deadline: Long, silence: Boolean, pin: Boolean): Map<String, Any> {
    if (prefs.getInt("id", 0) == id) return reconcile(id)
    clear()
    if (prefs.contains("id") || deadline <= System.currentTimeMillis()) return status()
    val enableSilence = silence && canSilence() && configuration != null
    val enablePin = pin && activityManager.lockTaskModeState == ActivityManager.LOCK_TASK_MODE_NONE &&
      lastActivity.get()?.hasWindowFocus() == true
    if (!enableSilence && !enablePin) return status()

    check(prefs.edit().putInt("id", id).putLong("deadline", deadline)
      .putBoolean("silence", enableSilence).putBoolean("pin", enablePin).commit())
    schedule(deadline)
    if (enableSilence && !attempt("activate rule") { activateSilence() }) {
      // Keep ownership so a partially created rule can be removed on close.
      attempt("remove incomplete rule") { removeSilence() }
    }
    if (enablePin) attempt("start lock task") { lastActivity.get()?.startLockTask() }
    return status()
  }

  fun reconcile(activeId: Int?): Map<String, Any> {
    if (prefs.getInt("id", 0) != activeId || prefs.getBoolean("closing", false) ||
      System.currentTimeMillis() >= prefs.getLong("deadline", 0)) clear()
    return status()
  }

  fun expire() {
    if (!prefs.contains("id")) return
    val deadline = prefs.getLong("deadline", 0)
    if (System.currentTimeMillis() >= deadline) clear()
    else schedule(deadline)
  }

  fun clear() {
    if (!prefs.contains("id")) return
    check(prefs.edit().putBoolean("closing", true).commit())
    val silenceCleared = !prefs.getBoolean("silence", false) || attempt("remove rule") {
      removeSilence()
      check(prefs.edit().remove("silence").commit())
    }
    val pinCleared = !prefs.getBoolean("pin", false) || attempt("stop lock task") {
      if (activityManager.lockTaskModeState != ActivityManager.LOCK_TASK_MODE_NONE) {
        val activity = checkNotNull(lastActivity.get()?.takeUnless { it.isDestroyed })
        activity.stopLockTask()
      }
      check(prefs.edit().remove("pin").commit())
    }
    if (silenceCleared && pinCleared) {
      check(prefs.edit().clear().commit())
      alarms.cancel(alarmIntent(0))
      alarms.cancel(alarmIntent(1))
      callback?.let(handler::removeCallbacks)
      callback = null
    }
  }

  private fun schedule(deadline: Long) {
    val wait = (deadline - System.currentTimeMillis()).coerceAtLeast(0)
    callback?.let(handler::removeCallbacks)
    callback = Runnable { FocusProtection(app).expire() }.also { handler.postDelayed(it, wait) }
    // The in-process timer is supplemented by a wakeup alarm if JS is suspended or Android kills the process.
    attempt("schedule wakeup") { alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, deadline, alarmIntent(0)) }
    if (canScheduleExact()) attempt("schedule exact wakeup") {
      alarms.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, deadline, alarmIntent(1))
    }
  }

  private fun alarmIntent(requestCode: Int) = PendingIntent.getBroadcast(
    app, requestCode, Intent(app, FocusExpiryReceiver::class.java), PendingIntent.FLAG_IMMUTABLE
  )

  private fun canScheduleExact() = Build.VERSION.SDK_INT < 31 || alarms.canScheduleExactAlarms()

  private fun canSilence() = Build.VERSION.SDK_INT >= 29 && notifications.isNotificationPolicyAccessGranted

  @Suppress("DEPRECATION")
  private fun activateSilence() {
    val policy = ZenPolicy.Builder().disallowAllSounds().allowAlarms(true)
      .allowCalls(ZenPolicy.PEOPLE_TYPE_STARRED).allowRepeatCallers(true).hideAllVisualEffects().build()
    val rule = AutomaticZenRule(
      "Coffee Break", null, configuration, conditionId, policy,
      NotificationManager.INTERRUPTION_FILTER_PRIORITY, true
    )
    notifications.setAutomaticZenRuleState(
      notifications.addAutomaticZenRule(rule), Condition(conditionId, "Sessão de foco", Condition.STATE_TRUE)
    )
  }

  private fun ownRules() = notifications.automaticZenRules.filterValues {
    it.conditionId == conditionId && it.configurationActivity?.packageName == app.packageName
  }

  private fun removeSilence() {
    if (!canSilence()) {
      if (Build.VERSION.SDK_INT >= 29) error("Notification policy access is unavailable")
      return
    }
    for (id in ownRules().keys) {
      notifications.setAutomaticZenRuleState(id, Condition(conditionId, "Sessão encerrada", Condition.STATE_FALSE))
      check(notifications.removeAutomaticZenRule(id) || notifications.getAutomaticZenRule(id) == null)
    }
  }

  private fun status(): Map<String, Any> {
    val silence = canSilence()
    var ruleActive = false
    if (silence && prefs.getBoolean("silence", false)) attempt("read rule") {
      ruleActive = ownRules().any { (id, rule) ->
        rule.isEnabled && (Build.VERSION.SDK_INT < 35 ||
          notifications.getAutomaticZenRuleState(id) == Condition.STATE_TRUE)
      }
    }
    val lockMode = if (prefs.getBoolean("pin", false)) activityManager.lockTaskModeState
      else ActivityManager.LOCK_TASK_MODE_NONE
    return mapOf(
      "silenceSupported" to (Build.VERSION.SDK_INT >= 29),
      "silenceAllowed" to silence,
      "silenceActive" to ruleActive,
      "canScheduleExact" to canScheduleExact(),
      "canKiosk" to app.getSystemService(DevicePolicyManager::class.java).isLockTaskPermitted(app.packageName),
      "pinActive" to (lockMode == ActivityManager.LOCK_TASK_MODE_PINNED),
      "kioskActive" to (lockMode == ActivityManager.LOCK_TASK_MODE_LOCKED),
      "cleanupPending" to prefs.getBoolean("closing", false)
    )
  }

  private fun attempt(operation: String, action: () -> Unit): Boolean = try {
    action()
    true
  } catch (error: RuntimeException) {
    Log.w("CoffeeBreakFocus", operation, error)
    false
  }

  companion object {
    private val handler = Handler(Looper.getMainLooper())
    private var callback: Runnable? = null
    private var lastActivity = WeakReference<Activity>(null)
  }
}

class FocusExpiryReceiver : BroadcastReceiver() {
  override fun onReceive(context: Context, intent: Intent) {
    val protection = FocusProtection(context)
    if (intent.action == Intent.ACTION_BOOT_COMPLETED) protection.clear()
    else protection.expire()
  }
}
