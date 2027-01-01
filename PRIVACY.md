# Privacidad de Vincora

Vincora no utiliza cuentas propias, anuncios, rastreadores ni analítica de uso.

## Contactos y sincronización

La aplicación consulta el proveedor de contactos de Android y solicita permiso para leerlos y modificarlos. Los contactos locales siguen en el teléfono. Las cuentas sincronizadas pueden utilizar los servicios de sus aplicaciones de cuenta elegidas por el usuario; Vincora no administra esa sincronización ni transmite la agenda a GitHub.

La copia de ajustes no incluye contactos. Los archivos vCard se crean, importan y comparten únicamente por las acciones del usuario.

## Actualizaciones

El actualizador consulta la API de GitHub Releases de KoalaSan/Vincora. Si el usuario elige descargar una versión, obtiene el manifiesto y la APK por HTTPS, verifica el hash, el paquete, la versión y el certificado antes de abrir el instalador del sistema. Android solicita confirmación. Las actualizaciones nunca incluyen información de contactos.

## Informes de problemas

Un informe guarda solo resúmenes acotados de fallos técnicos en las preferencias privadas locales: clase de excepción y nombres de código, sin mensajes de error, Logcat, contactos, cuentas, archivos ni contenido del portapapeles. La inclusión de esos resúmenes en el informe es opcional, desactivada por defecto. Se pueden borrar desde el formulario.

El usuario escribe el problema, revisa el contenido y elige compartirlo u abrir un borrador de incidencia de GitHub. El informe no se envía automáticamente. GitHub puede publicar la incidencia si el usuario la envía; hay que eliminar información privada antes de continuar.

## Permisos

- Contactos: acceso solicitado y revocable desde los ajustes de Android.
- Internet: actualizaciones de Vincora.
- Solicitud de instalación de paquetes: instalación de la APK verificada mediante Android con consentimiento.

Contacto de proyecto: https://github.com/KoalaSan/Vincora/issues (no envíes información personal ni agendas).
