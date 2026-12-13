# seatunnel-jev

## Français

Transform Python par ligne pour ajouter route, probabilité et empreinte SHA-256.

Copiez les deux fichiers Python sur chaque worker, définissez `JEV_API_KEY`, activez le transform Python et adaptez `example.conf`. La documentation utilisée correspond à la branche **Next**.

## English

Row-level Python Transform adding route, probability, and SHA-256 digest.

Copy `seatunnel_jev.py` and `jev_common.py` to every worker at `/opt/seatunnel-jev/`, export `JEV_API_KEY` to the worker process, enable the Python transform and allowlist `/usr/bin/python3`, then adapt `example.conf`. This transform is documented on the SeaTunnel **Next** branch; check availability in your deployed version.

## Español

Transformación Python por fila que añade ruta, probabilidad y huella SHA-256.

Copie ambos archivos Python en cada worker, defina `JEV_API_KEY`, active la transformación Python y adapte `example.conf`. La documentación utilizada es de la rama **Next**.

## Contract / Contrat / Contrato

`yes`, `no`, `review`, `failure`; threshold default `0.8`. `review` is a real undecided state. Empty or oversized input becomes `review`; transport or invalid-response errors become `failure`. The shared client caps input at 32 KiB, response at 100 KiB, timeout at 10 s and calls at 10,000 per process; YAML templates enforce their own input and response bounds. No raw input is logged by this project. User data goes to the TypeSafe Jev API.

FR : `review` exige une revue humaine ; `failure` signale une erreur. Le contenu est envoyé à l’API TypeSafe Jev.

ES: `review` requiere revisión humana; `failure` indica un error. El contenido se envía a la API TypeSafe Jev.

## TLS / TLS / TLS

FR : si votre installation Python ne trouve pas les certificats racines, définissez `SSL_CERT_FILE` vers un bundle CA valide (par exemple `certifi.where()`). Ne désactivez pas la vérification TLS.

EN: if Python cannot find root certificates, set `SSL_CERT_FILE` to a valid CA bundle (for example `certifi.where()`). Keep TLS verification enabled.

ES: si Python no encuentra los certificados raíz, defina `SSL_CERT_FILE` con un paquete CA válido (por ejemplo `certifi.where()`). Mantenga activa la verificación TLS.

## Development / Développement / Desarrollo

`python -m unittest discover -p "test_*.py" -v`

Platform / Plateforme / Plataforma: [SeaTunnel documentation](https://seatunnel.apache.org/docs/transforms/python/).

MIT license. Community project; not an official SeaTunnel integration.


## Mise à jour / Update / Actualización

Une nouvelle configuration séquentielle renouvelle le juge et le champ effectivement lu dans la ligne.

Refresh the client and row field when the sequential transform configuration changes.

Renovar el cliente y el campo de fila cuando cambia la configuración secuencial de la transformación.
