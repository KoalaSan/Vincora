package sh.hnet.contacts

import androidx.core.content.FileProvider

/** Separate provider class so the manifest merger does not combine APKs with contact-share paths. */
class VincoraUpdateProvider : FileProvider()
