# Entrega local — edição de vídeos curtos

> Registro da primeira entrega. Para a revisão com vídeo C e redes sociais, consulte
> [REVISAO_VIDEOS_REDES.md](REVISAO_VIDEOS_REDES.md).

Implementação em `codex/edicao-de-videos`, sem push, deploy ou publicação. A `main` não foi modificada.
Plano original localizado em `C:\FZF\miniportifolio\LANDING_PAGE_PLANO.md` e copiado para esta pasta.

## Implementação

- Landing PT `/edicao-de-videos/` e EN `/en/video-editing/`, com identidade e componentes do portfólio.
- Hero, trabalho real com player vertical, seis trechos em “Do bruto ao Short”, serviços, entrega,
  processo, FAQ e orçamento integrado ao formulário existente.
- Home PT/EN: cartão de serviço, link no cartão para clientes e assunto `video` no formulário.
- Canonical, hreflang recíproco, Open Graph, Twitter Card, Service/VideoObject e sitemap.
- Player nativo, sem autoplay, `preload="none"`, pausa fora da tela e ao ocultar a aba.
- Teclado, labels, mensagens de erro, skip link e redução de movimento.

## Arquivos para publicação futura

Novos:

- `edicao-de-videos/index.html`
- `en/video-editing/index.html`
- `css/video-editing.css`
- `js/video-cards.js`
- `media/edicao/` — MP4, pôster, seis quadros e recorte da legenda.
- `img/og/og-edicao-de-videos.jpg`
- `img/og/og-video-editing-en.jpg`

Alterados: `index.html`, `en/index.html`, `sitemap.xml`.
Documentação local: `docs/CONFIGURACAO.md`, `docs/LANDING_PAGE_PLANO.md`, este relatório e `docs/qa-edicao/`.
`styles.css`, `js/main.js`, `case-study.css` e `.htaccess` foram preservados.

## Mídia e adaptações do plano

A fonte foi somente lida: `C:\FZF\miniportifolio\exports\final\FZF_A_devlog03-antes-depois_1080x1920.mp4`.
Os cortes e timestamps vêm de `remotion/src/a/edit.ts`; a descrição do trabalho segue `PRODUCAO.md`.
Nenhum projeto da Factory, Remotion ou vídeo original foi alterado.

- Só A entra na página: C aguarda direitos comerciais, B não é apresentado.
- Um único trabalho ocupa um cartão amplo; não há carrossel ou espaços vazios para trabalhos inexistentes.
- Os seis tempos representam **a narração original**, não o timecode do vídeo longo.
- A amostra da fonte League Spartan é um recorte real da legenda, sem carregar uma fonte adicional.
- Como não foi localizada uma URL pública confirmada do Devlog #03, o link leva ao estudo de caso
  Ecos do Olimpo; o MP4 do Short também pode ser aberto diretamente.
- Não foi inventada uma data de publicação para o VideoObject. Não se promete elegibilidade a rich results.
- O vídeo e as legendas permanecem em português também na página EN, com aviso visível.

## Validação e medidas

Chromium local, páginas PT/EN em **375, 768 e 1440 px**: sem overflow horizontal nem erros de JavaScript.
Revisão visual das capturas; correção da altura do player para preservar 9:16.

Testados: reprodução com avanço de tempo e resolução 1080p, pausa fora da tela, navegação PT/EN,
links locais e âncoras, IDs únicos, associação de labels, JSON-LD, XML do sitemap, faststart do MP4,
skip link por teclado, FAQ por teclado, formulário vazio, assunto selecionado, campos extras,
sucesso e falha simulados, honeypot e retorno ao assunto após reset. Home PT/EN em mobile/desktop.
Fallback sem JavaScript e preferência de movimento reduzido também verificados.

**Zero mensagens reais:** todas as requisições de formulário dos testes foram interceptadas.
Nenhum MP4 foi requisitado no carregamento inicial das seis combinações de idioma/largura.

| Recurso | Tamanho efetivo |
|---|---:|
| HTML PT | 21.185 bytes |
| HTML EN | 20.886 bytes |
| CSS específico | 7.042 bytes |
| JS específico | 1.288 bytes |
| Pôster WebP | 15.170 bytes |
| Seis quadros + recorte de legenda | 44.976 bytes |
| Vídeo A web | 8.604.425 bytes (8,60 MB) |
| Vídeo A original | 22.402.282 bytes (22,40 MB) |
| OG PT / EN | 48.386 / 48.005 bytes |

MP4: H.264, 1080×1920, 30 fps, 42,4 s, AAC copiado do original, moov antes de mdat.
FFmpeg ebur128 mediu **−14,1 LUFS**, pico verdadeiro **−1,5 dBFS** na versão web.
Recodificação visual: libx264, preset medium, CRF 25, yuv420p, faststart.

Não foram medidos Core Web Vitals nem desempenho em conexão móvel real. Os recursos compartilhados
(fontes, Boxicons, CSS e JS existentes) são adicionais aos tamanhos acima. Valores de Resource Timing
para recursos externos podem ser zero por restrições de origem; não são um total confiável de tráfego.
Não houve teste com leitor de tela real, Safari/iOS ou dispositivo físico. O teste do Formspree verifica
interface e contrato do pedido com respostas simuladas, não entrega real de e-mail.

Evidências: `qa-edicao/browser-results.json`, `interaction-results.json`, `resource-sizes.json`,
`video-probe.json`; scripts `check_browser.py` e `check_static.py`. Não há dependências novas.

## Prévia e reprodução dos testes

Na raiz do repositório:

```powershell
python -m http.server 8879 --bind 127.0.0.1
```

Abra `http://127.0.0.1:8879/edicao-de-videos/` ou `http://127.0.0.1:8879/en/video-editing/`.
Use HTTP local: os caminhos absolutos de recursos não são destinados a abrir por `file://`.
Em outro terminal, com o Playwright já disponível no ambiente:

```powershell
python docs/qa-edicao/check_static.py
python docs/qa-edicao/check_browser.py
```

Capturas completas: `qa-edicao/pt-375.png`, `pt-768.png`, `pt-1440.png` e equivalentes `en-*`.
Também há capturas das homes e do estado de erro simulado do formulário.

## Publicação futura — somente após aprovação

1. Revisar esta branch, os textos e o vídeo. Confirmar se a Hostinger publica automaticamente por Git
   antes de qualquer merge/push. Não houve acesso ao hPanel nesta implementação.
2. Fazer backup dos arquivos atualmente publicados.
3. Enviar as novas pastas e imagens listadas acima para `public_html`, preservando caminhos e nomes;
   depois substituir as duas homes e `sitemap.xml`. As dependências compartilhadas já devem existir.
4. Não enviar `docs/`, capturas, scripts de teste, `.git/` nem os materiais originais de produção.
5. Limpar o cache da Hostinger/CDN se ativo. Os novos CSS/JS usam `?v=20261113`; os compartilhados
   continuam com a versão existente.
6. Conferir as duas URLs em HTTPS, troca PT/EN, pôster, play/seek do vídeo, formulário e imagens OG.
   Confirmar suporte do servidor a requisições Range para seek eficiente. Um teste real de e-mail
   só deve ser feito com autorização explícita.
7. Em caso de problema, restaurar homes/sitemap do backup e retirar as duas novas rotas.

O C deve continuar fora dos arquivos publicados até a confirmação dos direitos comerciais.
