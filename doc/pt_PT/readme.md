# Academic Qualis — Manual do Utilizador

**Versão 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página do projeto](https://github.com/mpquemel/academicqualis)

## 1. Descrição

O **Academic Qualis** (`academicqualis`) é um extra do NVDA que consulta, num único atalho, o estrato **Qualis CAPES** de uma revista científica a partir do seu **ISSN** copiado para a área de transferência.

Com um único atalho pode:

- Ouvir o estrato mais recente da revista e o período de avaliação (por exemplo, `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Abrir um relatório histórico com todos os períodos de avaliação encontrados na base de dados e todas as áreas de avaliação da revista.
- Trabalhar totalmente **offline**: a base de dados está integrada no extra; não é feito qualquer acesso à rede e nada é enviado para lado nenhum.

O extra destina-se a investigadores, estudantes, editores e revisores que precisam de conhecer o estrato Qualis enquanto leem um artigo, redigem um trabalho ou comparam revistas candidatas.

## 2. Requisitos

- **NVDA 2026.1 ou posterior** (Python 3.13, 64-bit).
- **Windows 10 ou posterior**.
- **Não requer ligação à internet** — a base de dados é local e só de leitura.

## 3. Instalação

1. Transfira o pacote `academicqualis-1.0.0.nvda-addon`.
2. Abra o ficheiro diretamente ou aceda a **Menu NVDA → Ferramentas → Loja de extras → Instalar a partir de fonte externa** e selecione o ficheiro transferido.
3. Confirme o aviso de instalação e reinicie o NVDA quando lhe for pedido.
4. Prima **NVDA+Shift+Q** para consultar um ISSN.

Para o remover mais tarde: **Menu NVDA → Ferramentas → Loja de extras → Extras instalados → Academic Qualis → Remover**.

## 4. Comandos e atalhos de teclado

| Atalho | Categoria | Ação |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Consulta o ISSN na área de transferência. **Toque único:** anuncia o estrato e o período mais recentes. **Toque duplo:** abre o relatório histórico do Qualis Capes. **Terceiro toque ou mais:** ignorado (sem janela adicional). |

Pode personalizar este comando a qualquer momento em **Menu NVDA → Preferências → Definir comandos → Academic Qualis**.

> **Dica.** O script está marcado como "falar a pedido": no modo de voz *a pedido* do NVDA (falar mediante pedido), premir **NVDA+Shift+Q** continua a anunciar o resultado, pois o comando constitui um pedido explícito do utilizador.

## 5. Como o ISSN é lido

1. Copie um texto que contenha um ISSN — não precisa de ser apenas o ISSN. Por exemplo, pode selecionar a frase completa `Publicado em Revista X, ISSN 0004-2749, vol. 13` e premir **Ctrl+C**.
2. Prima **NVDA+Shift+Q**.
3. O extra extrai do texto o primeiro ISSN **válido**: aceita os formatos `1234-5678` (com hífen) e `12345678` (sem hífen), sem distinção entre maiúsculas e minúsculas no dígito de controlo `X`.
4. O ISSN é validado através do respetivo **dígito de controlo** (ISO 3297). Números que não sejam um ISSN real — um código postal, uma data como `20260708`, um número de telefone — são ignorados e a pesquisa continua ao longo do texto.
5. Só após a validação é que a revista é pesquisada na base de dados integrada.

> **Nota.** Se surgirem vários ISSN no texto copiado, é utilizado o primeiro válido. Para consultar outro, copie apenas esse ISSN ou ajuste a seleção.

## 6. Utilização passo a passo

### 6.1 Toque único — estrato rápido

1. Copie um ISSN, por exemplo `0004-2749`.
2. Prima **NVDA+Shift+Q** uma vez.
3. O NVDA anuncia: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

O anúncio inclui sempre o período de avaliação, para que uma revista cuja última avaliação seja anterior ao quadriénio vigente não seja confundida com uma atual.

### 6.2 Toque duplo — relatório histórico completo

1. Com o mesmo ISSN ainda na área de transferência, prima **NVDA+Shift+Q** novamente (rapidamente).
2. O NVDA abre o relatório **Histórico Qualis Capes** em modo de navegação HTML, com:

- o **título da revista**;
- o **ISSN**;
- as **áreas de avaliação** — quando a revista tem mais do que uma área, todas são listadas (até 50; por exemplo, *Arquivos Brasileiros de Oftalmologia* surge em 20 áreas);
- o **histórico de avaliações**, uma linha por período encontrado: `2010-2012: B1`, `2021-2024: A4`.

3. Navegue pelo relatório com as teclas habituais do modo de navegação do NVDA: **H** para cabeçalhos, **K** para ligações e as setas para ler linha a linha. O relatório dispõe de um botão **Fechar** e de um botão **Copiar** (para copiar o texto para a área de transferência).
4. Prima **Enter** no botão Fechar (ou **Escape**) para regressar.

### 6.3 O que significam os períodos

A base de dados integrada abrange quatro períodos de avaliação:

| Período | Cobertura |
|---|---|
| 2010-2012 | Parcial (aparece apenas parte das revistas) |
| 2013-2016 | Parcial |
| 2017-2020 | Parcial |
| 2021-2024 | Avaliação completa (todas as revistas) |

Quando a revista não tem avaliação no período mais recente, o toque único mostra ainda assim o último período encontrado, claramente datado — por exemplo `Qualis B4 (2010-2012), ...`.

> **Dica.** Para comparar duas revistas, copie o primeiro ISSN, prima **NVDA+Shift+Q**, depois copie o segundo ISSN e prima novamente. Se o segundo toque for demasiado rápido após o primeiro, o extra interpreta-o como um toque duplo e abre o relatório da primeira revista; copie o novo ISSN (Ctrl+C) entre os dois toques — isso reinicia a sequência.

### 6.4 Leitura do resultado noutras situações

| O que acontece | O que ouve |
|---|---|
| A área de transferência não contém texto ou não pode ser lida | `Área de transferência vazia ou formato inválido.` |
| O texto não contém nenhum ISSN com dígito de controlo válido | `Nenhum ISSN válido encontrado na área de transferência.` |
| ISSN válido mas não presente na base de dados | `ISSN 0000-0000 não encontrado na base de dados Qualis.` |
| Revista encontrada | `Qualis <estrato> (<período>), <título>` |
| Não é possível ler o índice da base de dados | `Falha ao ler a base de dados.` (detalhes no registo do NVDA) |

## 7. Dicas para utilizadores cegos e com baixa visão

- O resultado é anunciado pela voz do NVDA, pelo que funciona com qualquer sintetizador e a qualquer velocidade de voz.
- O relatório de toque duplo é uma janela HTML navegável nativa do NVDA: respeita as suas definições do NVDA (nível de pontuação, modo de navegação, leitura de ligações).
- No relatório, o botão **Copiar** copia todo o texto para que o possa colar num e-mail, num relatório ou numa folha de cálculo.
- Nada é armazenado: o extra não guarda histórico das suas consultas nem grava qualquer ficheiro.

## 8. Configuração

Não existe painel de definições: o extra não tem opções para configurar. O atalho pode ser alterado em **Menu NVDA → Preferências → Definir comandos → Academic Qualis**.

## 9. Resolução de problemas

- **"Área de transferência vazia ou formato inválido"** — a área de transferência não contém texto ou outra aplicação está a bloqueá-la. Copie novamente o ISSN e repita.
- **"Nenhum ISSN válido encontrado na área de transferência"** — verifique se o texto copiado contém um ISSN; o dígito de controlo tem de estar correto (o último dígito, que pode ser `X`). Exemplo de ISSN válido: `0004-2749`.
- **"ISSN ... não encontrado na base de dados Qualis"** — a revista não está avaliada no Qualis (ou o seu ISSN foi alterado). Verifique o ISSN impresso pela revista ou na página da CAPES/Plataforma Sucupira.
- **"Falha ao ler a base de dados"** — o ficheiro de dados do extra está danificado; reinstale o extra. Os detalhes aparecem no registo do NVDA (**Menu NVDA → Ferramentas → Ver registo**).
- **O extra não diz nada** — confirme o comando em **Definir comandos** e verifique se o extra está ativado em **Loja de extras → Extras instalados**.

## 10. Histórico de versões

### 1.0.0

- Versão inicial.
- Consulta Qualis Capes por ISSN, com validação do dígito de controlo ISO 3297.
- Toque único para o estrato mais recente (com período de avaliação) e toque duplo para o relatório histórico completo.
- Base de dados Qualis 2010-2024 integrada (2021-2024 completa), com a lista de áreas de avaliação por revista.
- Interface e manual traduzidos para 17 idiomas.

## 11. Privacidade

O extra funciona totalmente offline: lê apenas o texto da área de transferência que copiou e a base de dados local incluída no pacote. Não se liga à internet, não envia dados nem grava ficheiros.

## 12. Licença

GPL v2 — a mesma licença do NVDA.

## 13. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
- Dados: CAPES / Plataforma Sucupira.
