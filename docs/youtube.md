# Publicar en YouTube

[Volver al README](../README.md)

Es optativo. Publica con una app de Google tuya, así que no usa la cuota ni las claves de nadie más. Se configura una vez:

1. Entrá a [console.cloud.google.com](https://console.cloud.google.com/) y creá un proyecto.
2. En **APIs y servicios**, habilitá **YouTube Data API v3** y **YouTube Analytics API**.
3. En la **pantalla de consentimiento**, elegí **Externo** y agregá tu cuenta como usuario de prueba.
4. En **Credenciales**, creá un **ID de cliente de OAuth** de tipo **App de escritorio** y bajá su JSON.
5. En la página del canal, abrí la configuración de YouTube, pegá el JSON y conectá la cuenta.

El cliente y sus permisos quedan en `youtube.json`, solo en tu computadora y fuera de git.

Un video se puede subir como privado, no listado o público, o programado. **Atención:** un video programado pasa a público solo cuando llega su hora, y los modos Mixto y Automático programan solos los videos terminados si el canal tiene horarios. Para que nada se publique solo, no le pongas horarios.
