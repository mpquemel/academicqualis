# Academic Qualis — Manual do Usuário

**Versão 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página do projeto](https://github.com/mpquemel/academicqualis)

## 1. Descrição

O **Academic Qualis** (`academicqualis`) é um complemento do NVDA que consulta, em um único atalho, o estrato **Qualis CAPES** de um periódico científico a partir do **ISSN** copiado para a área de transferência.

Com um único atalho você pode:

- Ouvir o estrato mais recente do periódico e o período de avaliação (por exemplo, `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Abrir um relatório histórico com todos os períodos de avaliação presentes na base e todas as áreas de avaliação do periódico.
- Funcionar totalmente **offline**: a base é embutida no complemento, nenhuma conexão de rede é feita e nada é enviado.

O complemento é voltado a pesquisadores, estudantes, editores e pareceristas que precisam saber o estrato Qualis ao ler um artigo, escrever um texto ou comparar periódicos candidatos.

## 2. Requisitos

- **NVDA 2026.1 ou superior** (Python 3.13, 64 bits).
- **Windows 10 ou superior**.
- **Nenhuma conexão com a internet é necessária** — a base é local e somente leitura.

## 3. Instalação

1. Baixe o pacote `academicqualis-1.0.0.nvda-addon`.
2. Abra o arquivo diretamente ou vá em **Menu NVDA → Ferramentas → Loja de Complementos → Instalar a partir de fonte externa** e selecione o arquivo baixado.
3. Confirme a instalação e reinicie o NVDA quando for solicitado.
4. Pressione **NVDA+Shift+Q** para consultar um ISSN.

Para remover depois: **Menu NVDA → Ferramentas → Loja de Complementos → Complementos instalados → Academic Qualis → Remover**.

## 4. Comandos e atalhos de teclado

| Atalho | Categoria | Ação |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Consulta o ISSN da área de transferência. **Toque único:** anuncia o estrato e o período mais recentes. **Toque duplo:** abre o relatório histórico do Qualis Capes. **Terceiro toque ou mais:** ignorado (nenhuma janela extra). |

Você pode personalizar este gesto a qualquer momento em **Menu NVDA → Preferências → Definir Gestos → Academic Qualis**.

> **Dica.** O script está marcado como "falar sob demanda": no modo de fala *sob demanda* do NVDA, pressionar **NVDA+Shift+Q** ainda fala o resultado, porque o comando é um pedido explícito do usuário.

## 5. Como o ISSN é lido

1. Copie um texto que contenha um ISSN — não precisa ser só o ISSN. Por exemplo, você pode selecionar a frase inteira `Publicado em Revista X, ISSN 0004-2749, v. 13` e pressionar **Ctrl+C**.
2. Pressione **NVDA+Shift+Q**.
3. O complemento extrai do texto o primeiro ISSN **válido**: aceita os formatos `1234-5678` (com hífen) e `12345678` (sem hífen), sem diferenciar maiúsculas no dígito verificador `X`.
4. O ISSN é validado pelo **dígito verificador** (ISO 3297). Números que não são um ISSN de verdade — um CEP, uma data como `20260708`, um telefone — são ignorados e a busca continua pelo texto.
5. Só depois de validado o periódico é procurado na base embutida.

> **Nota.** Se aparecerem vários ISSNs no texto copiado, o primeiro válido é usado. Para outro, copie só aquele ISSN ou ajuste a seleção.

## 6. Uso passo a passo

### 6.1 Toque único — estrato rápido

1. Copie um ISSN, por exemplo `0004-2749`.
2. Pressione **NVDA+Shift+Q** uma vez.
3. O NVDA anuncia: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

O anúncio sempre inclui o período de avaliação, para que um periódico cuja última avaliação é mais antiga que o quadriênio vigente não seja confundido com um atual.

### 6.2 Toque duplo — relatório histórico completo

1. Com o mesmo ISSN ainda na área de transferência, pressione **NVDA+Shift+Q** de novo (rapidamente).
2. O NVDA abre o relatório **Histórico Qualis Capes** em modo de navegação (HTML), com:

- o **título do periódico**;
- o **ISSN**;
- as **áreas de avaliação** — quando o periódico tem mais de uma área, todas são listadas (até 50; por exemplo, *Arquivos Brasileiros de Oftalmologia* aparece em 20 áreas);
- o **histórico de avaliações**, uma linha por período encontrado: `2010-2012: B1`, `2021-2024: A4`.

3. Navegue pelo relatório com as teclas usuais do modo de navegação do NVDA: **H** para cabeçalhos, **K** para links, setas para ler linha a linha. O relatório tem um botão **Fechar** e um botão **Copiar** (para copiar o texto para a área de transferência).
4. Pressione **Enter** no botão Fechar (ou **Escape**) para voltar.

### 6.3 O que os períodos significam

A base embutida cobre quatro períodos de avaliação:

| Período | Cobertura |
|---|---|
| 2010-2012 | Parcial (só parte dos periódicos aparece) |
| 2013-2016 | Parcial |
| 2017-2020 | Parcial |
| 2021-2024 | Avaliação completa (todos os periódicos) |

Quando o periódico não tem avaliação no período mais recente, o toque único ainda mostra o último período encontrado, claramente datado — por exemplo `Qualis B4 (2010-2012), ...`.

> **Dica.** Para comparar dois periódicos, copie o primeiro ISSN, pressione **NVDA+Shift+Q**, depois copie o segundo ISSN e pressione de novo. Se o segundo toque for rápido demais após o primeiro, o complemento entende como toque duplo e abre o relatório do primeiro periódico; copie o novo ISSN (Ctrl+C) entre os dois toques — isso reinicia a sequência.

### 6.4 Lendo o resultado em outras situações

| O que acontece | O que você ouve |
|---|---|
| A área de transferência não tem texto ou não pode ser lida | `Área de transferência vazia ou formato inválido.` |
| O texto não tem ISSN com dígito verificador válido | `Nenhum ISSN válido encontrado na área de transferência.` |
| ISSN válido, mas não está na base | `ISSN 0000-0000 não localizado na base do Qualis.` |
| Periódico encontrado | `Qualis <estrato> (<período>), <título>` |
| O índice da base não pode ser lido | `Falha ao ler o banco de dados.` (detalhes no log do NVDA) |

## 7. Dicas para usuários cegos e com baixa visão

- O resultado é anunciado pela fala do NVDA, então funciona com qualquer sintetizador e em qualquer velocidade de fala.
- O relatório do toque duplo é uma janela HTML navegável nativa do NVDA: respeita suas configurações (nível de pontuação, modo de navegação, leitura de links).
- No relatório, o botão **Copiar** copia o texto todo para você colar em um e-mail, um relatório ou uma planilha.
- Nada é armazenado: o complemento não guarda histórico das suas consultas e não grava arquivo algum.

## 8. Configuração

Não há painel de configurações: o complemento não tem opções a configurar. O atalho pode ser alterado em **Menu NVDA → Preferências → Definir Gestos → Academic Qualis**.

## 9. Solução de problemas

- **"Área de transferência vazia ou formato inválido"** — a área de transferência não tem texto ou outro aplicativo a está segurando. Copie o ISSN de novo e repita.
- **"Nenhum ISSN válido encontrado na área de transferência"** — verifique se o texto copiado tem um ISSN; o dígito verificador precisa estar correto (o último dígito, que pode ser `X`). Exemplo de ISSN válido: `0004-2749`.
- **"ISSN ... não localizado na base do Qualis"** — o periódico não é avaliado no Qualis (ou o ISSN mudou). Confira o ISSN impresso pelo periódico ou na página da CAPES/Plataforma Sucupira.
- **"Falha ao ler o banco de dados"** — o arquivo de dados do complemento está danificado; reinstale o complemento. Detalhes aparecem no log do NVDA (**Menu NVDA → Ferramentas → Ver log**).
- **O complemento não fala nada** — confira o gesto em **Definir Gestos** e se o complemento está ativado em **Loja de Complementos → Complementos instalados**.

## 10. Histórico de versões

### 1.0.0

- Versão inicial.
- Consulta Qualis Capes por ISSN, com validação de dígito verificador ISO 3297.
- Toque único para o estrato mais recente (com período de avaliação), toque duplo para o relatório histórico completo.
- Base Qualis 2010-2024 embutida (2021-2024 completa), com a lista de áreas de avaliação de cada periódico.
- Interface e manual traduzidos em 17 idiomas.

## 11. Privacidade

O complemento funciona inteiramente offline: lê apenas o texto da área de transferência que você copiou e a base local que acompanha o pacote. Não se conecta à internet, não envia dados e não grava arquivos.

## 12. Licença

GPL v2 — mesma licença do NVDA.

## 13. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
- Dados: CAPES / Plataforma Sucupira.
