# Relatórios das IAs

Esta pasta (`relatorios/`) guarda, de forma impecável, metódica e escalável, os relatórios de todas as IAs que trabalham neste repositório. O objetivo é que qualquer pessoa — ou qualquer IA — consiga, só lendo esta pasta, saber o que foi pedido, o que foi feito, com que prova e qual é o próximo passo.

## Princípios de organização

1. **Um trabalho, um relatório.** Cada alteração, análise ou entrega relevante gera um arquivo próprio.
2. **Nada se apaga.** Relatórios antigos nunca são apagados nem sobrescritos. Correções e continuações são novos relatórios que citam os anteriores.
3. **Ordem cronológica automática.** O nome do arquivo começa pela data e hora, então a listagem da pasta já fica em ordem do mais antigo para o mais recente.
4. **Escalável.** O padrão não depende da quantidade de IAs, de projetos ou de relatórios: basta seguir o nome e a estrutura abaixo. Se um dia a pasta crescer muito, os relatórios continuam localizáveis por data, projeto ou IA pelo próprio nome do arquivo.
5. **Sem segredos.** Nunca colocar senhas, tokens, chaves ou dados pessoais sensíveis nos relatórios.

## Padrão de nome do arquivo

```
AAAA-MM-DD-HHMM-projeto-ia-assunto.md
```

| Parte | Regra | Exemplo |
|---|---|---|
| `AAAA-MM-DD` | Data no fuso `America/Sao_Paulo` | `2026-12-22` |
| `HHMM` | Hora e minuto (24 h), no mesmo fuso | `1801` |
| `projeto` | Projeto ou área do trabalho, minúsculas, sem acentos, hífens no lugar de espaços | `matematico10` |
| `ia` | Nome da IA responsável, minúsculas, sem acentos | `claude` |
| `assunto` | Assunto curto, minúsculas, sem acentos, hífens no lugar de espaços | `criacao-pasta-relatorios` |

Exemplo completo: `2026-12-22-1801-matematico10-claude-criacao-pasta-relatorios.md`

- Arquivo salvo diretamente em `relatorios/`, sem subpastas.
- Extensão sempre `.md` (Markdown).
- Se dois relatórios caírem no mesmo minuto, diferenciar pelo assunto — nunca reutilizar um nome existente.

## Estrutura obrigatória de cada relatório

Todo relatório deve conter, nesta ordem:

1. **Título** — assunto do trabalho.
2. **Data e hora** — `AAAA-MM-DD HH:MM`, fuso `America/Sao_Paulo`.
3. **Projeto** — projeto ou área a que o trabalho pertence.
4. **IA responsável** — qual IA fez o trabalho.
5. **Entrada** — o pedido recebido, exatamente como foi solicitado, e os dados de partida (arquivos, links, valores) usados.
6. **Saída** — o que foi feito e entregue: arquivos criados ou alterados (com caminho), decisões tomadas e resultado final.
7. **Prova** — como conferir: link ou caminho do que foi entregue, commit, tela, teste ou verificação feita, com o resultado observado. Sem prova, o trabalho não é dado como concluído.
8. **Próximo** — próximo passo sugerido e pendências, se houver. Se nada faltar, escrever `Nada pendente.`

### Modelo para copiar

```markdown
# <Assunto do trabalho>

- **Data e hora:** AAAA-MM-DD HH:MM (America/Sao_Paulo)
- **Projeto:** <projeto>
- **IA responsável:** <ia>

## Entrada

<Pedido recebido e dados de partida.>

## Saída

<O que foi feito e entregue, com caminhos dos arquivos.>

## Prova

<Como conferir: link, commit, teste ou verificação, e o resultado.>

## Próximo

<Próximo passo e pendências, ou "Nada pendente.">
```

## Relação com o README geral

O README geral do repositório resume o estado do projeto e aponta para esta pasta. Os detalhes de cada trabalho ficam aqui, nos relatórios, seguindo a regra acima.
