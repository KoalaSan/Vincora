<div align="center">
  <img src="metadata/en-US/icon.png" width="104" alt="Icono de Vincora">
  <h1>Vincora</h1>
  <p>Tu agenda Android. Contactos privados, organizados y siempre a tu alcance.</p>
  <a href="https://github.com/KoalaSan/Vincora/actions/workflows/verify.yml"><img alt="Verificación" src="https://github.com/KoalaSan/Vincora/actions/workflows/verify.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="Licencia GPL-3.0" src="https://img.shields.io/badge/licencia-GPL--3.0-blue"></a>
</div>

## Qué es Vincora

Vincora es una agenda de contactos basada en el proveedor de contactos de Android. No crea una cuenta propia ni sube la agenda a un servidor. Puedes utilizarla con contactos locales o con las cuentas que tu sistema sincroniza, como CardDAV mediante DAVx⁵.

- **Contactos:** lista, buscador por múltiples campos, favoritos, perfiles, fotos, llamadas, mensajes y correo electrónico.
- **Organización:** cuentas visibles, etiquetas, selección múltiple, sugerencias de duplicados, vinculación y fusión con confirmación.
- **Importar y exportar:** vCard 2.1, 3.0 y 4.0, selección de cuentas, fotos opcionales y deshacer importaciones.
- **Widgets:** contacto individual y favoritos; respetan la configuración del teléfono.
- **Diseño:** Material 3 Expressive con la paleta verde y morada de la colección, modos claro, oscuro y AMOLED, Material You opcional.
- **Idiomas:** español, inglés y polaco. La paridad de recursos en español se verifica automáticamente.
- **Actualizaciones:** comprueba GitHub Releases y verifica paquete, versión, hash y certificado antes de ofrecer el instalador de Android.
- **Informes:** diagnóstico opcional, local y revisable; el usuario decide si abre un borrador de incidencia en GitHub.

## Descarga y estado

El proyecto está en desarrollo. Las APK de **prueba** son artefactos de [GitHub Actions](https://github.com/KoalaSan/Vincora/actions/workflows/verify.yml), disponibles cuando finaliza una compilación correcta. No equivalen a una versión estable. Las futuras versiones estables, firmadas con una clave persistente de Vincora, estarán en [GitHub Releases](https://github.com/KoalaSan/Vincora/releases) únicamente después de su verificación y aprobación.

- Android 14 (API 34) o superior.
- Identificador estable: `es.koalasan.vincora`.
- Identificador de prueba: `es.koalasan.vincora.debug`.
- Versión de desarrollo actual: **0.1.0**, código de versión 6.

Las capturas del proyecto original se han retirado de la documentación de Vincora para no presentarlas como capturas propias. Las nuevas capturas deberán obtenerse de una compilación real.

## Privacidad y permisos

| Permiso | Motivo |
|---|---|
| Leer y escribir contactos | Mostrar, editar e importar la agenda de Android. |
| Internet | Consultar las versiones y descargar sus APK desde GitHub. No se transmite la agenda. |
| Solicitar instalación de paquetes | Abrir el instalador de Android después de verificar una actualización; requiere autorización del usuario. |

Más información: [privacidad](PRIVACY.md). Para reportar problemas, usa Ajustes → **Reportar un problema** o las [incidencias de Vincora](https://github.com/KoalaSan/Vincora/issues). No publiques nombres, números de teléfono ni una copia de tu agenda.

## Desarrollo

Requisitos: JDK 21, SDK Android 37.2 y Build Tools 37.0.0. Gradle utiliza el wrapper del repositorio.

```bash
git clone https://github.com/KoalaSan/Vincora.git
cd Vincora
python3 scripts/check_spanish_resources.py
bash ./gradlew :app:testDebugUnitTest :app:lintDebug :app:assembleDebug
```

- [Guía de contribución](CONTRIBUTING.md).
- [Procedimiento de compilación y firma de candidatos](docs/RELEASING.md).
- [Licencia y atribución](docs/ATTRIBUTION.md).

## Organización

```text
app/        Aplicación Kotlin/Jetpack Compose, recursos y pruebas
docs/       Atribución y procedimiento de entrega
metadata/   Descripciones y notas de versión localizadas
scripts/    Validadores reproducibles
.github/    Verificación CI y preparación manual de candidatos
gradle/     Wrapper y dependencias versionadas
```

No se incluyen APKs compiladas, claves de firma, contraseñas ni datos privados en el árbol de código.

## Licencia y origen

Vincora deriva de [HKr Contacts](https://git.hnet.sh/hkr/contacts) v0.2.3, commit [4229db1c8f965f8bb5d9ed7052de4f0b5f598286](https://github.com/legal-hkr/contacts/commit/4229db1c8f965f8bb5d9ed7052de4f0b5f598286), y respeta su historial, créditos y licencia [GPL-3.0](LICENSE). Se conserva el espejo original de [legal-hkr/contacts](https://github.com/legal-hkr/contacts) como referencia. Las contribuciones y notas de HKr siguen disponibles en [atribución](docs/ATTRIBUTION.md).
