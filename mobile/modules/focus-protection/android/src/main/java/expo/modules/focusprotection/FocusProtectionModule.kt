package expo.modules.focusprotection

import android.content.Intent
import android.net.Uri
import android.provider.Settings
import expo.modules.kotlin.functions.Queues
import expo.modules.kotlin.modules.Module
import expo.modules.kotlin.modules.ModuleDefinition

class FocusProtectionModule : Module() {
  private val context get() = requireNotNull(appContext.reactContext)
  private fun controller() = FocusProtection(context, appContext.currentActivity)

  override fun definition() = ModuleDefinition {
    Name("CoffeeBreakFocusProtection")

    AsyncFunction("openSilenceSettings") {
      context.startActivity(
        Intent(Settings.ACTION_NOTIFICATION_POLICY_ACCESS_SETTINGS)
          .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
      )
    }.runOnQueue(Queues.MAIN)

    AsyncFunction("openAlarmSettings") {
      context.startActivity(
        Intent(Settings.ACTION_REQUEST_SCHEDULE_EXACT_ALARM, Uri.parse("package:${context.packageName}"))
          .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
      )
    }.runOnQueue(Queues.MAIN)

    AsyncFunction("start") { id: Int, deadline: Double, silence: Boolean, pin: Boolean ->
      controller().start(id, deadline.toLong(), silence, pin)
    }.runOnQueue(Queues.MAIN)

    AsyncFunction("reconcile") { activeId: Int? ->
      controller().reconcile(activeId)
    }.runOnQueue(Queues.MAIN)
  }
}
