// Vincora suite palette, generated from the shared suite-palette.json.
package sh.hnet.contacts.ui.theme

import androidx.compose.material3.ColorScheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.ui.graphics.Color

private val SuiteLight = lightColorScheme(
        primary = Color(0xFF2E7D5B),
        onPrimary = Color(0xFFFFFFFF),
        primaryContainer = Color(0xFFA5F0C9),
        onPrimaryContainer = Color(0xFF103D2A),
        inversePrimary = Color(0xFF8AD8B0),
        secondary = Color(0xFF7950C4),
        onSecondary = Color(0xFFFFFFFF),
        secondaryContainer = Color(0xFFEADDFF),
        onSecondaryContainer = Color(0xFF38206E),
        tertiary = Color(0xFF50665D),
        onTertiary = Color(0xFFFFFFFF),
        tertiaryContainer = Color(0xFFD3EBDD),
        onTertiaryContainer = Color(0xFF19362B),
        background = Color(0xFFF7F9F6),
        onBackground = Color(0xFF19211C),
        surface = Color(0xFFF7F9F6),
        onSurface = Color(0xFF19211C),
        surfaceVariant = Color(0xFFDEE8E0),
        onSurfaceVariant = Color(0xFF404A43),
        surfaceTint = Color(0xFF2E7D5B),
        inverseSurface = Color(0xFF2C352E),
        inverseOnSurface = Color(0xFFEBF3EC),
        error = Color(0xFFBA1A1A),
        onError = Color(0xFFFFFFFF),
        errorContainer = Color(0xFFFFDAD6),
        onErrorContainer = Color(0xFF410002),
        outline = Color(0xFF6E7970),
        outlineVariant = Color(0xFFBFCBC0),
        scrim = Color(0xFF000000),
        surfaceBright = Color(0xFFF7F9F6),
        surfaceDim = Color(0xFFD8DFD8),
        surfaceContainerLowest = Color(0xFFFFFFFF),
        surfaceContainerLow = Color(0xFFF0F5F0),
        surfaceContainer = Color(0xFFEAF0EA),
        surfaceContainerHigh = Color(0xFFE4EBE4),
        surfaceContainerHighest = Color(0xFFDCE5DD),
)
private val SuiteDark = darkColorScheme(
        primary = Color(0xFF8AD8B0),
        onPrimary = Color(0xFF113B28),
        primaryContainer = Color(0xFF20573E),
        onPrimaryContainer = Color(0xFFA5F0C9),
        inversePrimary = Color(0xFF2E7D5B),
        secondary = Color(0xFFD8C2FF),
        onSecondary = Color(0xFF3C2373),
        secondaryContainer = Color(0xFF563995),
        onSecondaryContainer = Color(0xFFF0E4FF),
        tertiary = Color(0xFFB4D3C3),
        onTertiary = Color(0xFF23392F),
        tertiaryContainer = Color(0xFF354F44),
        onTertiaryContainer = Color(0xFFD3EBDD),
        background = Color(0xFF101510),
        onBackground = Color(0xFFE1E9E1),
        surface = Color(0xFF101510),
        onSurface = Color(0xFFE1E9E1),
        surfaceVariant = Color(0xFF404A43),
        onSurfaceVariant = Color(0xFFC2CDC3),
        surfaceTint = Color(0xFF8AD8B0),
        inverseSurface = Color(0xFFE1E9E1),
        inverseOnSurface = Color(0xFF2C352E),
        error = Color(0xFFFFB4AB),
        onError = Color(0xFF690005),
        errorContainer = Color(0xFF93000A),
        onErrorContainer = Color(0xFFFFDAD6),
        outline = Color(0xFF8A988C),
        outlineVariant = Color(0xFF404A43),
        scrim = Color(0xFF000000),
        surfaceBright = Color(0xFF343E36),
        surfaceDim = Color(0xFF101510),
        surfaceContainerLowest = Color(0xFF0B100C),
        surfaceContainerLow = Color(0xFF171E18),
        surfaceContainer = Color(0xFF1D251E),
        surfaceContainerHigh = Color(0xFF263027),
        surfaceContainerHighest = Color(0xFF303B31),
)

internal val SuiteAmoled = SuiteDark.copy(
        background = Color(0xFF000000),
        surface = Color(0xFF000000),
        surfaceDim = Color(0xFF000000),
        surfaceContainerLowest = Color(0xFF000000),
        surfaceContainerLow = Color(0xFF0B0B0B),
        surfaceContainer = Color(0xFF111111),
        surfaceContainerHigh = Color(0xFF191919),
        surfaceContainerHighest = Color(0xFF222222),
        surfaceBright = Color(0xFF222222),
)

fun suiteColorScheme(dark: Boolean, amoled: Boolean = false): ColorScheme = when {
    dark && amoled -> SuiteAmoled
    dark -> SuiteDark
    else -> SuiteLight
}

internal fun ColorScheme.asAmoled(): ColorScheme = copy(
        background = Color(0xFF000000),
        surface = Color(0xFF000000),
        surfaceDim = Color(0xFF000000),
        surfaceContainerLowest = Color(0xFF000000),
        surfaceContainerLow = Color(0xFF0B0B0B),
        surfaceContainer = Color(0xFF111111),
        surfaceContainerHigh = Color(0xFF191919),
        surfaceContainerHighest = Color(0xFF222222),
        surfaceBright = Color(0xFF222222),
)
