/* SPDX-License-Identifier: Apache-2.0 — KoalaSan Android suite diagnostic reports. */
package es.koalasan.suite.report

import android.app.Activity
import android.app.AlertDialog
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.text.InputFilter
import android.widget.CheckBox
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.Spinner
import android.widget.ArrayAdapter
import android.widget.ScrollView
import android.widget.TextView
import org.json.JSONArray
import org.json.JSONObject
import java.util.Locale
import java.util.concurrent.atomic.AtomicBoolean

/** Local, bounded, privacy-safe diagnostics. No network, telemetry, token or account access. */
object SuiteReports {
    private const val PREFS = "suite_diagnostics_v1"
    private val once = AtomicBoolean(false)
    private val repoName = Regex("KoalaSan/[A-Za-z0-9._-]+")
    private val codeName = Regex("[A-Za-z0-9_.$<>-]{1,140}")
    private fun text(es: String, en: String): String = if (Locale.getDefault().language == "es") es else en

    /** Keep only exception class + code frame names, never messages, Logcat or personal contents. */
    @JvmStatic fun install(context: Context) {
        if (!once.compareAndSet(false, true)) return
        val app = context.applicationContext
        val previous = Thread.getDefaultUncaughtExceptionHandler() ?: return
        Thread.setDefaultUncaughtExceptionHandler { thread, error ->
            try {
                val store = app.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
                val entries = JSONArray(store.getString("crashes", "[]") ?: "[]")
                val next = JSONArray()
                for (i in maxOf(0, entries.length() - 3) until entries.length()) next.put(entries.getJSONObject(i))
                val trace = JSONArray()
                error.stackTrace.asSequence().take(12).forEach { frame ->
                    if (codeName.matches(frame.className) && codeName.matches(frame.methodName)) {
                        trace.put(JSONObject().put("class", frame.className).put("method", frame.methodName).put("line", frame.lineNumber.coerceAtLeast(-1)))
                    }
                }
                val kind = error.javaClass.name.takeIf(codeName::matches) ?: "Throwable"
                next.put(JSONObject().put("kind", kind).put("minute", System.currentTimeMillis() / 60_000L).put("frames", trace))
                store.edit().putString("crashes", next.toString()).commit()
            } catch (_: Throwable) {
                // Diagnostic logging must never prevent Android's normal crash handling.
            } finally { previous.uncaughtException(thread, error) }
        }
    }

    /** Voluntary reporting; the user sees the exact report before opening a GitHub draft. */
    @JvmStatic fun show(activity: Activity, repo: String) {
        require(repoName.matches(repo))
        if (activity.isFinishing || activity.isDestroyed) return
        val dp = activity.resources.displayMetrics.density
        val layout = LinearLayout(activity).apply {
            orientation = LinearLayout.VERTICAL
            setPadding((20 * dp).toInt(), (12 * dp).toInt(), (20 * dp).toInt(), (8 * dp).toInt())
        }
        val intro = TextView(activity).apply { text = SuiteReports.text("Describe el problema. No introduzcas contraseñas, notas, contactos, archivos, contenido del portapapeles ni texto privado.", "Describe the problem. Do not enter passwords, notes, contacts, files, clipboard content or private typed text.") }
        layout.addView(intro)
        val categories = arrayOf(text("Cierre inesperado", "Crash"), text("Interfaz", "Interface"), text("Actualización", "Update"), text("Función", "Feature"), text("Rendimiento", "Performance"), text("Otro", "Other"))
        val category = Spinner(activity).apply { adapter = ArrayAdapter(activity, android.R.layout.simple_spinner_dropdown_item, categories) }
        layout.addView(category)
        val details = EditText(activity).apply {
            hint = SuiteReports.text("¿Qué ha pasado? ¿Cómo se reproduce?", "What happened? How can it be reproduced?")
            setSingleLine(false); minLines = 3; maxLines = 6
            filters = arrayOf(InputFilter.LengthFilter(700))
        }
        layout.addView(details)
        val include = CheckBox(activity).apply {
            text = SuiteReports.text("Incluir fallos técnicos locales (opcional)", "Include local technical crash summaries (optional)")
            isChecked = false
        }
        layout.addView(include)
        val scroll = ScrollView(activity).apply { addView(layout) }
        AlertDialog.Builder(activity).setTitle(text("Reportar un problema", "Report a problem"))
            .setView(scroll).setNegativeButton(android.R.string.cancel, null)
            .setNeutralButton(text("Borrar diagnósticos", "Clear diagnostics")) { _, _ ->
                activity.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().remove("crashes").apply()
            }
            .setPositiveButton(text("Vista previa", "Preview")) { _, _ ->
                val type = categories[category.selectedItemPosition]
                preview(activity, repo, type, details.text.toString(), include.isChecked)
            }.show()
    }

    @Suppress("DEPRECATION") private fun preview(a: Activity, repo: String, type: String, description: String, include: Boolean) {
        val appInfo = a.packageManager.getPackageInfo(a.packageName, 0)
        val code = if (Build.VERSION.SDK_INT >= 28) appInfo.longVersionCode else appInfo.versionCode.toLong()
        val name = a.packageManager.getApplicationLabel(a.applicationInfo).toString().take(80)
        val version = appInfo.versionName?.take(64) ?: "?"
        val title = "[$name $version] $type"
        val body = buildString {
            appendLine("## $type")
            appendLine(description.trim().ifEmpty { "(sin descripción / no description)" }.take(700))
            appendLine(); appendLine("## Diagnóstico / Diagnostics (v1)")
            appendLine("App: $name")
            appendLine("Paquete / package: ${a.packageName}")
            appendLine("Versión / version: $version ($code)")
            appendLine("Android API: ${Build.VERSION.SDK_INT}")
            if (include) {
                val saved = a.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString("crashes", "[]") ?: "[]"
                val data = runCatching { JSONArray(saved) }.getOrDefault(JSONArray())
                // Do not copy raw preference text; reselect only fields that pass the schema.
                for (i in maxOf(0, data.length()-2) until data.length()) {
                    val entry = data.optJSONObject(i) ?: continue
                    val kind = entry.optString("kind").takeIf(codeName::matches) ?: continue
                    appendLine(); appendLine("Crash: $kind")
                    val frames = entry.optJSONArray("frames") ?: continue
                    for (n in 0 until minOf(frames.length(), 5)) {
                        val f=frames.optJSONObject(n) ?: continue
                        val cls=f.optString("class"); val method=f.optString("method")
                        if (codeName.matches(cls) && codeName.matches(method)) appendLine("  $cls#$method:${f.optInt("line", -1)}")
                    }
                }
            }
            appendLine(); appendLine("Report prepared voluntarily in the app. No Logcat, identifiers, private app data or exception messages collected.")
        }
        val content = TextView(a).apply { text = SuiteReports.text("Si el repositorio es público, el informe también podrá ser público. Revisa y elimina cualquier dato privado antes de abrir GitHub. Tú decides si lo publicas.\n\n", "If the repository is public, the report may also be public. Review and remove private information before opening GitHub. You decide whether to publish it.\n\n") + body; setTextIsSelectable(true); setPadding(24,16,24,16) }
        AlertDialog.Builder(a).setTitle(text("Revisa el informe", "Review report"))
            .setView(ScrollView(a).apply { addView(content) })
            .setNegativeButton(android.R.string.cancel, null)
            .setNeutralButton(text("Compartir texto", "Share text")) { _, _ ->
                a.startActivity(Intent.createChooser(Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, "$title\n\n$body"), text("Compartir diagnóstico", "Share diagnostics")))
            }
            .setPositiveButton(text("Abrir informe en GitHub", "Open GitHub report")) { _, _ ->
                val parts = repo.split('/')
                val url = Uri.Builder().scheme("https").authority("github.com").appendPath(parts[0]).appendPath(parts[1]).appendPath("issues").appendPath("new").appendQueryParameter("title", title).appendQueryParameter("body", body.take(3500)).build()
                try { a.startActivity(Intent(Intent.ACTION_VIEW, url)) } catch (_: Exception) {
                    AlertDialog.Builder(a).setMessage(text("No hay navegador disponible. Usa Compartir texto para exportar el informe.", "No browser available. Use Share text to export the report.")).setPositiveButton(android.R.string.ok, null).show()
                }
            }.show()
    }
}
