// Penguin.money: o desenho do Penguin, numa fonte só.
// O jogo (mascote.js) monta o Penguin animado a partir daqui, e ferramentas/gerar_pagina.py copia o mesmo desenho
// para o símbolo #pinguim das páginas (marca, ementa, imagens). As classes m-* são as partes que ganham vida no CSS.
// As cores em degradê (pg-*) ficam em GRADIENTES, gravados uma vez por página dentro do <svg class="simbolos">.
// Coordenadas: centro em x = 244, pés em y ≈ 330, gorro com pompom no alto (y ≈ 84).

export const GRADIENTES = `<linearGradient id="pg-costas" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A6E98"/><stop offset=".55" stop-color="#1D4466"/><stop offset="1" stop-color="#112B42"/></linearGradient>
<radialGradient id="pg-barriga" cx=".42" cy=".32" r=".78"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".62" stop-color="#EEF5F9"/><stop offset="1" stop-color="#CFE1EC"/></radialGradient>
<linearGradient id="pg-ambar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7C46A"/><stop offset="1" stop-color="#DC8C22"/></linearGradient>
<linearGradient id="pg-gorro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5B97C6"/><stop offset=".5" stop-color="#2F6690"/><stop offset="1" stop-color="#1F4E73"/></linearGradient>
<radialGradient id="pg-pompom" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C9DDEA"/></radialGradient>
<radialGradient id="pg-olho" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#2B4A66"/><stop offset="1" stop-color="#0B1D2C"/></radialGradient>`;

export const PINGUIM = `<ellipse class="m-sombra" cx="244" cy="339" rx="80" ry="8" fill="#0E2A40" opacity=".16"/>
<g class="m-ave"><g class="m-pulo"><g stroke="#0E2A40" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
<g class="m-pes"><path d="M196 330c4-12 34-13 40-1c-10 10-31 10-40 1Z" fill="url(#pg-ambar)"/><path d="M252 329c6-12 36-11 40 1c-9 9-31 9-40-1Z" fill="url(#pg-ambar)"/><path d="M207 329l2 7M218 327v9M229 328l-1 7M263 328l1 7M274 327v9M285 329l-2 7" fill="none" stroke="#B36F12" stroke-width="1.4"/></g>
<g class="m-corpo">
<path class="m-asa" d="M316 204C348 224 360 266 346 296C334 288 320 266 310 246Z" fill="url(#pg-costas)"/>
<path class="m-asa-e" d="M172 204C140 224 128 266 142 296C154 288 168 266 178 246Z" fill="url(#pg-costas)"/>
<path d="M244 110C302 110 332 166 332 236C332 298 298 328 244 328C190 328 156 298 156 236C156 166 186 110 244 110Z" fill="url(#pg-costas)"/>
<path d="M244 178C285 178 306 216 306 256C306 300 281 321 244 321C207 321 182 300 182 256C182 216 203 178 244 178Z" fill="url(#pg-barriga)"/>
<path d="M222 268q22 9 44 0M228 290q16 7 32 0" fill="none" stroke="#C3D8E6" stroke-width="2"/>
<path d="M178 196C170 222 170 254 180 278" fill="none" stroke="#FFFFFF" stroke-width="6" opacity=".16"/>
<g class="m-cabeca">
<path d="M244 214C209 214 189 193 191 168C193 146 211 137 228 143C236 146 241 151 244 156C247 151 252 146 260 143C277 137 295 146 297 168C299 193 279 214 244 214Z" fill="url(#pg-barriga)"/>
<ellipse class="m-bochecha" cx="212" cy="190" rx="9" ry="5" fill="#F4A3A0" stroke="none" opacity=".6"/>
<ellipse class="m-bochecha" cx="276" cy="190" rx="9" ry="5" fill="#F4A3A0" stroke="none" opacity=".6"/>
<g class="m-olho"><g class="m-pupila"><circle cx="228" cy="172" r="9.5" fill="url(#pg-olho)" stroke="none"/><circle cx="231.4" cy="168.4" r="3.4" fill="#fff" stroke="none"/><circle cx="225" cy="175.6" r="1.5" fill="#fff" stroke="none" opacity=".85"/><circle cx="260" cy="172" r="9.5" fill="url(#pg-olho)" stroke="none"/><circle cx="263.4" cy="168.4" r="3.4" fill="#fff" stroke="none"/><circle cx="257" cy="175.6" r="1.5" fill="#fff" stroke="none" opacity=".85"/></g></g>
<path class="m-olho-feliz" opacity="0" d="M219 174q9-10 18 0M251 174q9-10 18 0" fill="none" stroke="#0E2A40" stroke-width="3.6"/>
<path class="m-sobrancelha" opacity="0" d="M218 156q9-5 18-1M252 155q9-4 18 1" fill="none" stroke="#0E2A40" stroke-width="2.6"/>
<g class="m-bico"><path class="m-bico-baixo" d="M236 191Q244 201 252 191Q244 197 236 191Z" fill="#C47F1C"/><path d="M231 183Q244 176 257 183Q251 195 244 197Q237 195 231 183Z" fill="url(#pg-ambar)"/><path d="M238 182q6-2 12 0" fill="none" stroke="#FFF1D6" stroke-width="1.6" opacity=".9"/></g>
<g class="m-gorro">
<path d="M194 140C196 100 292 100 294 140Z" fill="url(#pg-gorro)"/>
<path d="M216 136c2-16 8-26 16-31M244 136v-34M272 136c-2-16-8-26-16-31" fill="none" stroke="#1A4466" stroke-width="1.4" opacity=".55"/>
<path d="M187 134Q244 120 301 134L302 149Q244 135 186 149Z" fill="url(#pg-ambar)"/>
<path d="M196 139l2 7M208 136l1 8M220 134l1 8M232 133v8M244 132v8M256 133v8M268 134l-1 8M280 136l-1 8M292 139l-2 7" fill="none" stroke="#B36F12" stroke-width="1.2" opacity=".7"/>
<circle class="m-pompom" cx="244" cy="97" r="13" fill="url(#pg-pompom)"/>
</g>
</g>
<g class="m-cachecol">
<path class="m-ponta" d="M268 222L280 268L298 262L288 220Z" fill="url(#pg-ambar)"/>
<path d="M283 268l-1 7M289 266l0 7M295 264l1 7" fill="none" stroke="#C47F1C" stroke-width="2"/>
<path d="M273 238l17-5M276 250l17-5" fill="none" stroke="#FFF1D6" stroke-width="2.2" opacity=".9"/>
<path d="M186 206C221 223 267 223 302 206L306 225C267 242 221 242 182 225Z" fill="url(#pg-ambar)"/>
<path d="M185 213C221 230 267 230 304 213M184 219C221 236 267 236 305 219" fill="none" stroke="#FFF1D6" stroke-width="2.2" opacity=".9"/>
</g>
</g>
</g></g></g>`;

// recorte do rosto (para retratos redondos)
export const VIEWBOX_CORPO = '84 72 320 278';
export const VIEWBOX_ROSTO = '168 80 152 152';
