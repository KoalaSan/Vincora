# Contribuir a Vincora

Las incidencias del proyecto se mantienen en [KoalaSan/Vincora](https://github.com/KoalaSan/Vincora/issues). Usa el formulario de problemas, versión y pasos reproducibles sin datos personales. No publiques números, nombres ni archivos vCard reales.

Para contribuir:

1. Crea una rama a partir de `main`.
2. Respeta las convenciones Kotlin y Material 3 existentes. Mantén las traducciones y evita modificar identificadores Android o datos de usuario.
3. Ejecuta `python3 scripts/check_spanish_resources.py`.
4. Con JDK 21 y Android SDK 37.2, ejecuta `bash ./gradlew :app:testDebugUnitTest :app:lintDebug :app:assembleDebug`.
5. Abre una solicitud de cambios con las pruebas y, cuando proceda, capturas de la aplicación real.

No subas archivos de firma ni APKs al código fuente. Se preserva la licencia GPL-3.0 y la atribución de HKr Contacts. Los cambios al original se coordinan por [su proyecto independiente](https://git.hnet.sh/hkr/contacts).
