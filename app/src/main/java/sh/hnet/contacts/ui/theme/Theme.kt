package sh.hnet.contacts.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.MaterialExpressiveTheme
import androidx.compose.material3.MotionScheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.SideEffect
import androidx.activity.compose.LocalActivity
import androidx.core.view.WindowCompat
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import sh.hnet.contacts.ContactsApplication

enum class AppearanceMode { SYSTEM, LIGHT, DARK, AMOLED }

data class AppearanceSettings(val mode: AppearanceMode = AppearanceMode.SYSTEM, val dynamicColor: Boolean = false)

/** Fixed suite colors by default; the Material You palette is an independent opt-in. */
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun ContactsTheme(content: @Composable () -> Unit) {
    val context = LocalContext.current
    val app = context.applicationContext as ContactsApplication
    val appearance by app.preferences.appearance.collectAsStateWithLifecycle(AppearanceSettings())
    val dark = when (appearance.mode) {
        AppearanceMode.SYSTEM -> isSystemInDarkTheme()
        AppearanceMode.LIGHT -> false
        AppearanceMode.DARK, AppearanceMode.AMOLED -> true
    }
    val amoled = appearance.mode == AppearanceMode.AMOLED
    val base = if (appearance.dynamicColor) {
        if (dark) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
    } else suiteColorScheme(dark)
    val colorScheme = if (amoled) base.asAmoled() else base
    val activity = LocalActivity.current
    SideEffect {
        activity?.window?.let { window ->
            WindowCompat.getInsetsController(window, window.decorView).apply {
                isAppearanceLightStatusBars = !dark
                isAppearanceLightNavigationBars = !dark
            }
        }
    }
    MaterialExpressiveTheme(
        colorScheme = colorScheme,
        shapes = Shapes(
            extraSmall = RoundedCornerShape(8.dp), small = RoundedCornerShape(12.dp),
            medium = RoundedCornerShape(16.dp), large = RoundedCornerShape(24.dp), extraLarge = RoundedCornerShape(32.dp),
        ),
        motionScheme = MotionScheme.expressive(),
        content = content,
    )
}
