# Landing page "Edição de vídeos curtos": plano para aprovação

Status: **planejamento**. Nada foi alterado no repositório nem no site publicado.

---

## 1. O que existe hoje (inspecionado)

| Item | Situação |
|---|---|
| Repositório | `felipezfroes/portfolio-website`, clone local em `OneDrive\Documentos\02 - PROJETOS\DEV\projetos\portfolio-website`, branch `main` limpa e igual ao site publicado (`styles.css?v=20261104`). |
| Tecnologia | **HTML + CSS + JS puros**, sem build e sem dependências. Ícones Boxicons (CDN), fontes Google **Syne** (títulos) e **DM Sans** (texto). |
| Hospedagem | Hostinger (Apache/LiteSpeed, `.htaccess` com 404 e redirecionamentos). Publicação manual ou via Git no hPanel: ainda **não confirmado** (ver `docs/CONFIGURACAO.md` §5). |
| Idiomas | Duas árvores independentes: `/` (pt-BR) e `/en/`, com `canonical`, `hreflang` recíproco, Open Graph e JSON-LD por página, e `sitemap.xml` com as duas versões. |
| Identidade | Azul-marinho `#060f1a`/`#070e1b`, dourado `#ce9835`, cartões "glass", orbes desfocados + granulação no fundo, pílulas e botões arredondados. |
| Reutilizável | Cabeçalho/nav com seletor PT/EN e barra inferior mobile, rodapé, `.section-label`/`.section-title`, `.btn-primary`, `.service-card`, `.process-steps`, `case-study.css` (hero, breadcrumb, `case-section`, `case-cta`) e o **formulário de contato** (Formspree `xnppdwep` + fallback `mailto`, honeypot, assuntos por `data-key`, pré-seleção por `?assunto=`/`?topic=`). Todo o comportamento está em `js/main.js` e funciona em qualquer página que tenha `#contact-form`. |
| Hoje não existe | Nenhum player de vídeo no site; nenhum serviço de edição de vídeo listado. |

**Diferença de identidade:** o site usa Syne + DM Sans; os vídeos usam League Spartan + Manrope (identidade FZF Dev). Proposta: a página segue **as fontes do site**, para não destoar do domínio. A tipografia dos vídeos aparece dentro dos próprios vídeos e em um único detalhe (a amostra de legenda, seção "Do bruto ao Short"). Não carrega fonte nova.

---

## 2. Endereços

| Idioma | URL proposta |
|---|---|
| Português | `https://felipezfroes.com/edicao-de-videos/` |
| Inglês | `https://felipezfroes.com/en/video-editing/` |

Curtas para mandar em mensagem de prospecção e no mesmo padrão do site (pasta com `index.html`).

---

## 3. Estrutura visual (mobile primeiro)

```
┌ Cabeçalho do site (mesmo nav, PT | EN). Botão da direita: "Pedir orçamento" no lugar de "Baixar CV".
│
├ HERO
│   rótulo   EDIÇÃO DE VÍDEOS CURTOS · SHORTS · REELS · TIKTOK
│   título   Vídeos verticais com ritmo, legenda certa e acabamento de motion.
│   texto    Transformo vídeos longos, aulas, devlogs e conversas em cortes de 20–60 s
│            prontos para publicar.
│   [Pedir orçamento]  [Ver os trabalhos ↓]
│   à direita (abaixo, no celular): os dois trabalhos em "telas de celular" levemente
│   sobrepostas, com o quadro de abertura real de cada vídeo.
│   faixa de ficha técnica em mono: 1080×1920 · legendas palavra a palavra · áudio −14 LUFS
│
├ TRABALHOS  (3 colunas no desktop; rolagem horizontal com snap no celular)
│   ┌ A ─────────────┐ ┌ C ─────────────┐ ┌ B ┄┄┄┄┄┄┄┄┄┄┄┄┄┐
│   │ player 9:16     │ │ player 9:16     │ ┆ moldura vazia    ┆
│   │ Gamedev ·       │ │ Tecnologia ·    │ ┆ Podcast /        ┆
│   │ edição dinâmica │ │ educativo       │ ┆ entrevista       ┆
│   │ devlog 7:32 →   │ │ tutorial 5:26 → │ ┆ "em produção"    ┆
│   │ Short de 42 s   │ │ Short de 41 s   │ ┆ (sem data)       ┆
│   │ • o que foi     │ │ • o que foi     │ └┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┘
│   │   feito (fatos) │ │   feito (fatos) │
│   │ ↗ vídeo original│ │ ↗ vídeo original│
│   └─────────────────┘ └─────────────────┘
│
├ DO BRUTO AO SHORT  (a seção que diferencia a página)
│   Tira de quadros real do vídeo A com as marcas dos 6 cortes sobre a linha do tempo da
│   narração original. Ao lado, 4 decisões explicadas em uma linha cada: escolher o trecho
│   com gancho · cortar só em pausas · legenda revisada à mão · motion com assets reais do
│   projeto. Inclui uma amostra estática da legenda (League Spartan, palavra ativa em dourado).
│
├ SERVIÇOS  (reaproveita .service-card)
│   Cortes de vídeos longos · Edição a partir do material bruto ·
│   Legendas e motion graphics · Adaptação para as 3 plataformas (formato e áreas seguras)
│
├ O QUE VOCÊ RECEBE  (ficha técnica em mono, 1 coluna)
│   MP4 H.264 1080×1920 30 fps · áudio nivelado para redes · legendas revisadas ·
│   prévia para aprovação antes da versão final · [rodadas de ajuste: a definir]
│
├ PROCESSO  (reaproveita .process-steps)
│   1 Material e objetivo · 2 Seleção dos trechos · 3 Edição e prévia · 4 Ajustes e entrega
│
├ PERGUNTAS  (4–5 <details>, sem JS)
│   Que material preciso enviar? · Quanto tempo leva? · Quantas revisões? ·
│   Atende em inglês? · Publica por mim? (não: entrego o arquivo)
│
├ CTA + FORMULÁRIO  (o mesmo formulário do site, com o assunto "Edição de vídeos curtos"
│   já selecionado; campos opcionais: "Link do canal ou perfil" e "Prazo desejado")
│
└ Rodapé do site
```

**Para não parecer template:** só elementos tirados do trabalho real (quadros dos vídeos, a tira de cortes, números verdadeiros de duração e trechos, ficha técnica). Nada de depoimentos, logos de clientes, contadores ("+100 vídeos"), ícones decorativos em excesso, emojis ou texto com degradê. Texto em primeira pessoa, direto, no mesmo tom do portfólio.

**Player:** `<video>` nativo com `controls`, `playsinline`, `preload="none"` e pôster em WebP. Toca só ao clicar; ao iniciar um, os outros pausam. Sem autoplay com som. Com `prefers-reduced-motion`, nada se move sozinho.

---

## 4. Alterações necessárias

**Arquivos novos**
| Arquivo | Conteúdo |
|---|---|
| `edicao-de-videos/index.html` | Página PT (head completo: title, description, canonical, hreflang, OG, JSON-LD). |
| `en/video-editing/index.html` | Página EN, escrita para clientes internacionais (não tradução literal). |
| `css/video-editing.css` | Estilos só da página (~6–9 KB), usando as variáveis de `styles.css`. |
| `js/video-cards.js` | ~1,5 KB: um vídeo por vez, pausa ao sair da tela, rótulos PT/EN pelo `lang`. |
| `media/edicao/` | Versões web dos vídeos A e C (MP4 H.264 `faststart`) + pôsteres WebP. |
| `img/og/og-edicao-de-videos.jpg` e `og-video-editing-en.jpg` | Imagens de compartilhamento 1200×630 com quadros reais. |

**Arquivos alterados**
| Arquivo | Mudança |
|---|---|
| `index.html` e `en/index.html` | (1) novo cartão em "Serviços" levando à página; (2) link no cartão "Para clientes"; (3) nova opção no formulário: `data-key="video"`, "Edição de vídeos curtos" / "Short-form video editing", com campos extras. |
| `sitemap.xml` | As duas URLs novas, com `hreflang`. |
| `docs/CONFIGURACAO.md` | Novo assunto do formulário e a seção nova (para manutenção). |

**Não muda:** `styles.css`, `main.js`, `case-study.css`, `.htaccess`. Como esses arquivos não mudam, não é preciso trocar o `?v=` de cache nas outras páginas.

---

## 5. SEO básico e desempenho

- Title/description próprios em cada idioma; `canonical` + `hreflang` (`pt-BR`, `en`, `x-default`).
- JSON-LD: `Service` (provedor: a mesma `Person` da home) + um `VideoObject` por vídeo (nome, descrição, duração, pôster, `contentUrl`). Ajuda os vídeos a aparecer na busca.
- Meta: HTML ≈ 25 KB, CSS ≈ 8 KB, JS ≈ 2 KB, pôsteres ≈ 50 KB cada. Vídeo **só baixa no play**, então o carregamento inicial fica abaixo de ~300 KB além das fontes já usadas no site.
- Vídeos auto-hospedados na Hostinger (sem player de terceiros, sem cookies, sem recomendações de outros canais). Alternativa: incorporar do YouTube como não listado; é mais pesado e menos controlável, então não recomendo.

---

## 6. Como vou implementar e validar (depois da aprovação)

1. Branch `feat/edicao-de-videos` no repositório local. Nada de push nem publicação sem sua autorização.
2. Prévia local com um servidor estático do Python (já instalado, sem dependência nova).
3. Conferência em 375 px, 768 px e 1440 px; teclado e leitor de tela no player e no formulário; envio do formulário testado **interceptando** a chamada ao Formspree (sem mensagem real); links PT↔EN; validação do HTML e do JSON-LD.
4. Entrega: diff + capturas + lista de arquivos para publicar.

**Estimativa:** 6–9 h, incluindo os textos PT/EN e a seção "Do bruto ao Short".

---

## 7. Decisões que dependem de você

1. **URLs** da seção 2: ok?
2. **Preço:** recomendo "orçamento sob consulta" (sem valores na página). Se quiser mostrar "a partir de", me passe o valor.
3. **Prazo e revisões:** quantas rodadas de ajuste inclui e prazo típico. Sem isso, a página diz "combinados no orçamento".
4. **Contato:** só o formulário + e-mail (como no site) ou também WhatsApp / Calendly?
5. **Sprite do cavaleiro do RPG do Zero (vídeo C):** é arte sua ou de um pacote? Se for de pacote, confirme se a licença permite uso comercial antes de colocar o C na página.
6. **Home:** posso incluir o cartão e a opção do formulário na home PT/EN (seção 4)?
