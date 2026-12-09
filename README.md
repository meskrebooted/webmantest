# PS3 webMAN Remote

Telecomando mobile per una PlayStation 3 con **webMAN MOD**. Una sola pagina, nessuna libreria, nessun CDN.

## File

| File | A cosa serve |
| --- | --- |
| `index.html` | Tutta l'app: stile, schermate, comandi. |
| `manifest.json` | Manifest PWA (nome, colori, icone, `display: standalone`). |
| `sw.js` | Service worker minimale: apre l'app anche offline. |
| `icon-192.png`, `icon-512.png`, `icon-512-maskable.png` | Icone per la home screen. |
| `tools/make_icons.py` | Rigenera le icone (Python + Pillow). Non serve all'app. |

## Come si usa

1. Metti `index.html`, `manifest.json`, `sw.js` e le icone nella stessa cartella.
2. Servi la cartella da un indirizzo **http://** della rete locale, per esempio:
   `python3 -m http.server 8080`
3. Apri la pagina dal telefono, scrivi l'IP della PS3 in **Impostazioni → Connessione** e premi **Imposta IP**. L'IP resta salvato sul dispositivo.

Telefono e PS3 devono stare sulla stessa rete Wi‑Fi. La porta di webMAN MOD è di solito la 80, quindi l'IP basta.

## Come funziona l'invio dei comandi

Ci sono due metodi, si scelgono in **Impostazioni → Metodo di invio**. Il metodo resta salvato sul dispositivo.

1. **Silenzioso** (predefinito) — `fetch(url, { mode: 'no-cors' })`. Nessuna scheda, il comando parte subito. La risposta non si può leggere, quindi l'app sa solo se la richiesta è partita.
2. **Popup** (compatibilità) — `window.open(url)`: apre la pagina di comando, poi dopo circa 1,5 secondi la chiude e si torna all'app. Funziona con ogni versione di webMAN MOD.

Se il metodo silenzioso non parte (lo dice il messaggio a schermo e il registro comandi), passa a **Popup**: alcune reti e alcuni browser bloccano le richieste dirette alla PS3.

Tutto passa da due funzioni in `index.html`, `sendSilent(url)` e `sendToPS3(url)`. Un altro metodo, come un iframe nascosto, si può aggiungere solo lì.

## Installazione su iPhone (PWA)

1. Apri l'indirizzo dell'app in **Safari** (deve essere http:// nella rete locale, oppure un host con HTTPS).
2. Tocca **Condividi** (il quadrato con la freccia in su).
3. Tocca **Aggiungi a Home**.
4. Apri l'icona dalla home: l'app parte a schermo intero, senza barra degli indirizzi.

Nota: un vero file `.ipa` richiede Xcode su un Mac per la firma, quindi qui non c'è. Se in futuro serve davvero un `.ipa`, si può incapsulare questa stessa cartella con **Capacitor** su un Mac (`npx cap add ios`, poi build in Xcode) senza cambiare il codice dell'app.

## Limiti noti

- Safari blocca le richieste HTTP verso la PS3 se la pagina è servita in HTTPS (contenuto misto). Il test di connessione lo dice chiaramente.
- Il pulsante di test usa `fetch` con `mode: 'no-cors'`: se la richiesta non fallisce, la PS3 ha risposto, ma il browser non mostra lo stato HTTP.
- Gli stick sono a 8 direzioni, come gli endpoint di webMAN MOD (`analogL_up`, ecc.). Non c'è analogico continuo.
- I comandi disponibili dipendono dalla versione di webMAN MOD installata.

## Endpoint usati

Pad: `/pad.ps3?<key>` — `up`, `down`, `left`, `right`, `cross`, `circle`, `square`, `triangle`, `l1`, `l2`, `r1`, `r2`, `l3`, `r3`, `select`, `start`, `psbtn`, `analogL_up/down/left/right`, `analogR_up/down/left/right`, `release`, `off`, e sequenze unite da underscore (`down_l1_l2_r1_r2_l3_hold`).

Pagine: `/games.ps3`, `/index.ps3`, `/refresh.ps3`, `/xmb.ps3$exit`, `/xmb.ps3$reloadgame`, `/xmb.ps3$eject`, `/xmb.ps3$insert`, `/eject.ps3`, `/insert.ps3`, `/unmount.ps3`, `/reloadxmb.ps3`, `/file.ps3`, `/mount.ps3<percorso codificato>`, `/cpursx_ps3`, `/setup.ps3`, `/combos.html`, `/admin.ps3?`, `/extgd.ps3?status`, `/extgd.ps3`, `/restart.ps3`, `/reboot.ps3?soft`, `/reboot.ps3?hard`, `/shutdown.ps3`.
