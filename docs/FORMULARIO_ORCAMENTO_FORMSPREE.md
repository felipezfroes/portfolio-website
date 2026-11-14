# Formulário de orçamento — Formspree, etapa inicial

Implementação local em `codex/formulario-orcamento-formspree`, em 14/11/2026.
Sem publicação, novas dependências, banco, backend próprio, SMTP ou CRM.

## Arquivos de produção

- `edicao-de-videos/index.html` e `en/video-editing/index.html`: somente formulário e referência ao novo script.
- `js/quote-form.js`: comportamento exclusivo do formulário de orçamento.

Nenhuma alteração no CSS, `js/main.js`, home, vídeos, players ou outras seções.
O novo formulário usa `id="quote-form"`; o comportamento geral de `main.js` continua disponível
para navegação e idioma, mas seu controlador de contato não atua nesse formulário.

## Campos e contrato

| Campo enviado | Uso | Obrigatório |
| --- | --- | --- |
| `name` | Nome ou empresa, até 100 caracteres | Sim |
| `email` | E-mail de contato, até 150 caracteres | Sim |
| `reference` | Link completo HTTP/HTTPS sem credenciais, até 500 caracteres | Não |
| `content_type` | Podcast, tecnologia, games, negócios, outros | Não |
| `quantity` | 1, 3–5, 6–10, 20+, ainda não sei | Não |
| `engagement` | Pontual, teste, recorrente, ainda avaliando | Não |
| `message` | Mensagem livre, até 3.000 caracteres, sem tamanho mínimo | Não |

As opções são enviadas no idioma da página. Também são enviados `language`, `source` (rota da
landing), `_subject` (assunto fixo do orçamento) e `_gotcha` (honeypot vazio para visitantes).
Esses campos do navegador são metadados informativos, não prova confiável de origem nem status de servidor.
Não são enviados status comercial, data inventada, dados de pagamento ou parâmetros de resposta automática.

## Comportamento

- Mesmo endpoint: `https://formspree.io/f/xnppdwep`, POST com FormData e Accept application/json.
- Somente nome/empresa e e-mail são obrigatórios; os demais podem ficar vazios.
- Validação em PT/EN com mensagens ligadas aos campos e foco no primeiro erro.
- Botão e campos ficam desativados durante a requisição, impedindo duplo clique e edição perdida.
- Sucesso somente após resposta HTTP bem-sucedida; só então limpa os campos.
- Erros HTTP 400/403/422, 429, falhas de servidor e rede mostram mensagem e contato por e-mail.
- Em caso de erro, os dados são preservados e o usuário pode tentar novamente.
- Timeout de 20 s evita estado de carregamento indefinido. Não há reenvio automático.
- Falha de rede/timeout significa recebimento **incerto**; o servidor pode ter aceitado antes da
  conexão cair. A mensagem não afirma categoricamente que nada foi enviado.
- Bloqueio em memória do último conteúdo aceito, limitado à aba atual. Não há deduplicação persistente,
  proteção entre abas nem garantia de entrega exatamente uma vez.
- Honeypot preservado no cliente e no payload para o Formspree. Limites e demais proteções do backend
  continuam sendo os do serviço; validações do navegador não substituem validação no servidor.
- Sem JS, permanece um formulário POST nativo para o Formspree, com validação HTML dos campos e
  página de resposta do serviço. O contato direto por e-mail permanece disponível.

## Privacidade

O aviso informa finalidade (avaliar/responder ao pedido), responsável, processamento e armazenamento
pelo Formspree, notificação por e-mail, possível tratamento internacional e contato para correção ou
exclusão. Não há inscrição em marketing nem checkbox genérico obrigatório. Não coletamos anexos,
telefone, senhas ou pagamentos. Não há localStorage de dados do visitante.

A política do serviço informa processamento internacional e dados técnicos para segurança:
https://formspree.io/legal/privacy-policy/
Não se promete prazo de exclusão que ainda não tenha sido definido pelo responsável.

## Verificação do Formspree: confirmado versus pendente

Confirmado pelo código: endpoint existente mantido, contrato de campos, alternativa de e-mail
`felipefroes.dev@gmail.com` e ausência de novos mecanismos de resposta automática.

**Não confirmado na conta:** plano contratado, consumo mensal, destinatário real de notificações,
ativação do formulário, filtros ativos, regras obrigatórias do Workflow, respostas automáticas
preexistentes e registros efetivamente recebidos. O e-mail público/fallback não prova o destino
configurado no painel.

Foi tentada inspeção somente de leitura pelo Computer Use. A ferramenta interrompeu o acesso porque
não conseguiu determinar com segurança a URL do navegador Windows. Não houve tentativa de contornar
esse bloqueio, login, alteração de configuração ou envio real.

Documentação oficial consultada em 14/11/2026:

- Plano Free: a partir de **50 envios/mês**, até dois e-mails vinculados, visualização dos últimos
  **30 dias** no painel. Isso é limite de visualização, não exclusão automática dos dados antigos.
  https://help.formspree.io/articles/account-management/account-limits
- Limite geral publicado: **20 POSTs por minuto por formulário**; AJAX recebe HTTP 429 ao atingir
  limites. Não realizar teste de carga no endpoint real.
  https://help.formspree.io/articles/form-and-project-settings/system-limits
- Regras de validação e ações de notificação ficam em Workflow.
  https://help.formspree.io/articles/building-your-form/getting-started-with-workflow/
- Respostas ficam na aba **Submissions** do formulário. Exportação CSV/JSON depende do plano;
  a documentação lista Personal, Professional e Business.
  https://help.formspree.io/articles/form-and-project-settings/exporting-submissions

**Adequação inicial:** o serviço é compatível com o fluxo simples proposto. Se a conta for Free e o
volume somado dos formulários estiver dentro da cota, não há necessidade demonstrada de contratar
outro serviço. A home PT/EN usa o mesmo endpoint, portanto contatos gerais também consomem essa cota.
Sem acesso à conta, não é possível certificar a capacidade disponível ou o funcionamento das notificações.

## Conferência pendente no painel — antes de usar comercialmente

1. Abrir o formulário `xnppdwep` e conferir ativação, plano, consumo e limite mensal.
2. Em Workflow, conferir o destinatário verificado e a ação de notificação por e-mail.
3. Conferir validação de `name` e `email`. `message`, `reference`, `content_type`, `quantity` e
   `engagement` devem aceitar ausência/vazio. Não exigir `subject` ou `deadline`, removidos desta landing.
   Como o endpoint também atende as homes, revisar o impacto de qualquer regra antes de alterá-la.
4. Conferir antispam e domínio autorizado. Se CAPTCHA for obrigatório, é necessário integrar o
   desafio compatível antes de usar este AJAX; esta revisão não desativou proteção nem adicionou CAPTCHA.
5. Conferir que não exista ação de resposta automática ao visitante. Nenhuma foi criada pelo código.
6. Verificar em Submissions se contatos anteriores aparecem e comparar com mensagens já recebidas,
   inclusive pasta de spam. Isso pode confirmar parte do fluxo sem disparar novas mensagens.
7. Somente com autorização explícita posterior: enviar um teste PT e um EN, confirmar os campos no
   painel e a chegada das notificações à caixa configurada. Não tratar o mock como prova de e-mail entregue.

## Testes locais

`python docs/qa-orcamento/check_quote_form.py` inicia servidor efêmero e usa Playwright já instalado.
Todas as chamadas ao domínio Formspree são interceptadas; nenhum envio real é permitido pelo teste.

Cobertura: PT/EN em 375/768/1440; nome em branco/espaços; e-mail inválido; URL inválida;
mensagem acima do limite; mensagem curta e vazia; payload completo; envio apenas com obrigatórios;
honeypot; duplo submit pendente; sucesso e reset; repetição após sucesso na mesma aba;
HTTP 403/422/429/500; rede indisponível; timeout via AbortController; preservação dos campos e
nova tentativa; labels, IDs e foco; fallback sem JS; regressão básica da home.

O teste também compara o HTML com a base `main` e exige que apenas o formulário e a referência ao
script sejam diferentes. Evidências: `qa-orcamento/results.json` e seis PNGs. Capturas do formulário
ocultam somente o cabeçalho/barra fixa durante a captura, para não cobrir o formulário.
Validação em Chromium com largura móvel emulada; não certifica leitor de tela ou aparelho físico.
O teste novo substitui as antigas verificações de `#contact-form` **da landing** em `qa-edicao`;
as capturas antigas são históricas. Não houve teste de entrega real.

## Publicação futura

Após revisão e aprovação, enviar os dois HTMLs e `js/quote-form.js` preservando caminhos.
O script usa `?v=20261114`; os recursos compartilhados não mudaram. Conferir o painel antes do
uso comercial e limpar o cache dos HTMLs se necessário. Não publicar `docs/` ou scripts de teste.
Nenhum push, merge ou deploy foi realizado nesta implementação.
