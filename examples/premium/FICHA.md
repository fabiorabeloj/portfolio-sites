<a id="funções-e-limites"></a>

# Homologação do simulador de reservas

O simulador calcula a estadia em uma pousada fictícia, a Alto Lume. Testei se ele segue as regras escritas no próprio site.

**Resultado em 17/12/2026: 10 casos, 60 execuções, 60 aprovadas.** Cada caso rodou em português, inglês e espanhol, em computador (1440 px) e celular (390 px).

[Abrir o simulador](https://fabiorabeloj.github.io/portfolio-sites/examples/premium/site/reservar/) · [Roteiro automatizado](testes/homologar.py) · [Resultado de cada execução](testes/resultado.json)

## Casos de teste

| Caso | Regra | Entrada | Esperado | Obtido | Situação |
|---|---|---|---|---|---|
| R01 | Noite de sábado pede duas noites | Neblina, 06 a 07/03/2027 | Recusar | Recusou e explicou o mínimo | ✅ |
| R02 | Duas noites com sábado são aceitas | Neblina, 05 a 07/03/2027 | R$ 1.780 | R$ 1.780 | ✅ |
| R03 | Uma noite em dia comum é aceita | Neblina, 09 a 10/03/2027 | R$ 890 | R$ 890 | ✅ |
| R04 | Véspera de feriado pede duas noites | Neblina, 20 a 21/04/2027 | Recusar | Recusou e explicou o mínimo | ✅ |
| R05 | Quatro noites não têm desconto | Neblina, 08 a 12/03/2027 | R$ 3.560 | R$ 3.560 | ✅ |
| R06 | Cinco noites têm 10% de desconto | Neblina, 08 a 13/03/2027 | R$ 4.005 | R$ 4.005 | ✅ |
| R07 | Feriado cancela o desconto | Neblina, 19 a 24/04/2027 | R$ 4.450 | R$ 4.450 | ✅ |
| R08 | A saída vem depois da chegada | Neblina, 09 a 09/03/2027 | Recusar | Recusou e pediu outra data | ✅ |
| R09 | A chegada não fica no passado | Neblina, 10 a 14/12/2026 | Recusar | Recusou e avisou sobre a data | ✅ |
| R10 | Quatro pessoas só cabem no Mirante | Mirante, 05 a 07/03/2027 | R$ 2.980 e outras suítes bloqueadas | R$ 2.980 e outras suítes bloqueadas | ✅ |

| R01 · sábado recusado | R06 · desconto aplicado |
|---|---|
| <img src="testes/R01.png" width="380" alt="Simulador recusa a noite de 6 para 7 de março de 2027 e informa o mínimo de duas noites"> | <img src="testes/R06.png" width="380" alt="Simulador mostra cinco noites na Suíte Neblina por R$ 4.005, com 10% de desconto"> |

## Observações para melhoria

Nenhuma regra falhou. Dois textos podem confundir o hóspede e continuam abertos:

1. **No R01, a tela pede "Escolha a chegada e a saída" com as datas já escolhidas.** O motivo certo aparece logo abaixo, em vermelho. Sugestão: trocar o primeiro texto por "Datas não disponíveis para uma noite".
2. **No R07, o desconto some sem aviso.** Quem reserva cinco noites com feriado não sabe por que pagou o valor cheio. Sugestão: informar que feriado não tem desconto.

## Como repetir

```sh
pip install playwright
python testes/homologar.py
```

Execute na pasta `examples/premium`, com Python 3.10 ou superior. O roteiro usa o Microsoft Edge instalado. Para usar o Chrome, acrescente `--canal chrome`. O relógio da página fica em 17/12/2026, para o resultado não mudar com o dia.

Para conferir se o roteiro acusa erros, alterei duas regras em uma cópia: o mínimo de sábado e o início do desconto. Ele reprovou 18 das 60 execuções, nos casos R01, R05 e R07. Depois restaurei o código.

## O que ficou fora

- O simulador calcula valores no navegador. Não consulta vagas, não cobra e não confirma reserva.
- Os testes cobrem o cálculo e as recusas. Não medem carga, segurança ou uso por pessoas reais.
- A pousada, os preços e as regras são fictícios. As imagens foram geradas por IA e o site avisa isso no topo.

Projeto pessoal desenvolvido com apoio de IA. O [README](README.md) descreve o site completo, com 25 páginas.
