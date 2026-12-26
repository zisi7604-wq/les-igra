ЛЕСНОЙ КРАЙ — Netlify

Разворачивать через GitHub/Netlify, потому что проект использует Netlify Functions.
Build command: npm install
Publish directory: .
Functions directory: netlify/functions

Состояние общего мира хранится в Netlify Blobs. Это первая адаптация: перед открытием друзьям её нужно проверить в Preview/Production. Netlify Blobs не обеспечивает такую же атомарную блокировку, как исходный SQLite-сервер, поэтому при множестве одновременных записей возможны конфликты.
