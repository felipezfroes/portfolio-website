# Revisão local — vídeos e redes sociais

Branch: `codex/edicao-de-videos`. Sem push, deploy ou publicação nesta revisão.

## Alterações

- `edicao-de-videos/index.html` e `en/video-editing/index.html`: segundo player real, títulos
  profissionais de A/C, remoção de Remotion do texto público, VideoObject do C e seção de redes
  imediatamente depois dos dois trabalhos. O restante da estrutura foi preservado.
- `css/video-editing.css`: espaçamento entre os cartões e links sociais responsivos com hover discreto.
- `media/edicao/short-c.mp4` e `short-c-poster.webp`: cópias web derivadas do arquivo final C.
- Documentação e evidências em `docs/qa-edicao/revisao-videos-redes/`; testes atualizados para dois players.

## Diagnóstico

Os dois MP4s finais existem em `C:\FZF\miniportifolio\exports\final\`:
`FZF_A_devlog03-antes-depois_1080x1920.mp4` e `FZF_C_maquina-de-estados_1080x1920.mp4`.
O C não tinha referência HTML nem cópia web na entrega anterior: foi excluído intencionalmente
pela decisão de direitos do sprite. Não havia condição de renderização, importação ou caminho quebrado.
O pedido atual inclui o C na **prévia local**; não confirma a licença comercial nem autoriza publicação.

A expressão “Remotion Amostra/Sample” não estava nos títulos locais, mas havia menções públicas
à ferramenta no rótulo e nos itens do A. Todas essas menções foram removidas das duas landings.

## Redes

- YouTube: `https://www.youtube.com/@FZFDev/shorts`
- Instagram: `https://www.instagram.com/fzfdev/reels/`
- TikTok: `https://www.tiktok.com/@pheuk_gamedev`, confirmado diretamente pelo usuário nesta revisão.

Todos usam os ícones Boxicons já carregados, `target="_blank"` e `rel="noopener noreferrer"`,
com indicação acessível de nova aba. Sem embeds, contadores ou chamadas às APIs das redes.

## Mídia e publicação futura

A: 8.604.425 bytes; C: 3.809.286 bytes; pôster C: 12.800 bytes.
Ambos H.264/AAC, 1080×1920, 30 fps; A 42,4 s e C 41,2 s. MP4 com faststart.
Originais e projetos Remotion/Factory não foram modificados.

As URLs `/media/edicao/short-a.mp4` e `/media/edicao/short-c.mp4` são absolutas em relação à raiz
do domínio, compatíveis com a estrutura `public_html` já adotada. Numa futura publicação aprovada,
enviar ambos os MP4s/pôsteres, as duas páginas e o CSS. O CSS recebeu `?v=20261113b` para cache.
O comportamento do servidor Hostinger (MIME/Range) deverá ser conferido após eventual deploy;
a validação local não equivale a testar o ambiente de produção.

## Validação

`check_static.py`: caminhos locais, âncoras, IDs, labels, JSON-LD, sitemap e faststart dos dois MP4s.
`check_video_revision.py`: PT/EN em 375, 768 e 1440 px; dois players 9:16, resolução decodificada,
reprodução com avanço de tempo, pausa fora da tela e exclusividade entre players; nenhum download
inicial dos MP4s; três links sociais e ícones; títulos exatos e ausência de Remotion no texto público.
Formspree bloqueado durante os testes, sem mensagens reais. Sem dependências novas.
Capturas e resultados da rodada final estão em `qa-edicao/revisao-videos-redes/`.
Mobile foi emulado no Chromium, não em dispositivo físico. Nenhuma alegação de Core Web Vitals.

Prévia: na raiz, `python -m http.server 8879 --bind 127.0.0.1`; abrir
`http://127.0.0.1:8879/edicao-de-videos/` ou `http://127.0.0.1:8879/en/video-editing/`.
