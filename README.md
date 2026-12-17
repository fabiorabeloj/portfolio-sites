# Fabio Rabelo · sites para negócio local e painéis Power BI

Crio sites para apresentar seu negócio no celular e painéis em Power BI para acompanhar indicadores e comparar cenários. Confira as demonstrações para ver a apresentação, a navegação e os resultados dos exemplos.

**[Ver os sites no navegador](https://fabiorabeloj.github.io/portfolio-sites/)** · **[Ver painéis e mapas em Power BI](https://github.com/fabiorabeloj/portfolio-power-bi)**

## Alto Lume · caso de site premium

[Explorar o site](https://fabiorabeloj.github.io/portfolio-sites/examples/premium/site/) · [Homologação do simulador](examples/premium/FICHA.md)

Conceito de pousada com **25 páginas**, entradas em português, inglês e espanhol e simuladores localizados. Inclui três acomodações, experiências, seis guias em português, perguntas, contato, temas e galerias. As prévias de contato e da estadia ficam na própria página. Reserva confirmada, pagamento, disponibilidade real e administração não estão integrados.

O caso reaproveita a base genérica Alto Lume do serviço Site de experiência, de referência comercial **R$ 8.000**. É uma demonstração própria, sem cliente ou venda realizada. O escopo desta cópia é 25 páginas e três idiomas de entrada; não inclui material escolar.

## Três páginas para negócios locais

| [Barbearia Brasa](https://fabiorabeloj.github.io/portfolio-sites/barbearia.html) | [Studio Aurora](https://fabiorabeloj.github.io/portfolio-sites/salao.html) | [Chapa Quente](https://fabiorabeloj.github.io/portfolio-sites/hamburgueria.html) |
|---|---|---|
| ![Barbearia Brasa](previas/barbearia.jpg) | ![Studio Aurora](previas/salao.jpg) | ![Chapa Quente](previas/hamburgueria.jpg) |
| Barbearia: hora marcada, tabela de preços, tema escuro | Salão: serviços por categoria, horários, tema claro | Hamburgueria: cardápio, horário, pedido rápido |

> Negócios fictícios. As fotos foram geradas por IA e os contatos são simulados: os botões mostram um aviso em vez de abrir o WhatsApp ou o mapa. Não há envio de mensagens, pedidos ou reserva de horários.

## Painéis em Power BI

O [portfólio Power BI](https://github.com/fabiorabeloj/portfolio-power-bi) reúne dois estudos com dados de demonstração: comparação de roteiros de visitas em São Paulo e análise de vendas por canal. As prévias permitem conferir o mapa e o relatório sem abrir o Power BI.

## Outras demonstrações do acervo

| Projeto | Abrir | Código e documentação |
|---|---|---|
| Chapa Quente: motion design de 18 s sobre duas imagens de IA, com áudio original | [MP4](examples/video/chapa-quente-18s.mp4) · [quadros](examples/video/contato-quadros.jpg) | [Fontes, dependências e direitos](examples/video/README.md) |
| Pedidos em ordem: conferir e limpar uma planilha de pedidos fictícios | [Relatório interativo](https://fabiorabeloj.github.io/portfolio-sites/examples/automation/demo/resultado/relatorio.html) | [Código, fixture, 14 testes e reprodução](examples/automation/README.md) |

O vídeo é composição sobre imagens estáticas, com aviso de demonstração persistente. Não representa filmagem, campanha ou resultado comercial. A automação divide 12 linhas fictícias em quatro pedidos prontos, três duplicatas e cinco linhas para revisão. Não há envio, ERP, agenda ou conta real.

**English:** websites for local businesses and Power BI dashboards. This portfolio includes a fictional premium inn with 25 pages and Portuguese, English and Spanish entry points, three local-business landing pages, and other technical demonstrations. [Explore the sites](https://fabiorabeloj.github.io/portfolio-sites/) · [Power BI studies](https://github.com/fabiorabeloj/portfolio-power-bi).

## Informações técnicas

### Sites simples

- HTML, CSS e JavaScript puros, sem framework e sem etapa de build.
- Pensados primeiro para o celular; capturas completas em 390 px e 1440 px na pasta [`capturas/`](capturas/).
- Cada página tem chamada principal visível na primeira tela, preços ou cardápio sem precisar perguntar e, no fim, horário e informações de atendimento.

### Rodar localmente

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Abra http://127.0.0.1:8000. Encerre com `Ctrl+C`. As páginas também abrem diretamente no navegador. Não há build, instalação npm, API, banco ou chave para estes três conceitos.

Para explorar o premium, abra `/examples/premium/site/`. Para servir o caso separadamente, execute de `examples/premium`:

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory site
```

Encerre com `Ctrl+C`. Os caminhos relativos funcionam em subpasta. [Fontes, reprodução e direitos do premium](examples/premium/README.md).

### Hospedagem e indexação do premium

O site preserva `noindex`. Canonical, compartilhamento e sitemap usam `example.invalid` como referência neutra, descrita no README do pacote. `_headers` depende de suporte da hospedagem; GitHub Pages não aplica esse arquivo como configuração de cabeçalhos. Não há promessa de indexação ou de operação de uma pousada real.

### Verificar e reproduzir

```sh
python tools/verificar.py
```

Python 3.10+ e biblioteca padrão. O comando confere os hashes de proveniência, os manifestos SHA-256 dos exemplos e os arquivos/âncoras locais dos HTML incluídos. Não substitui testes de interação, revisão visual ou acessibilidade completa.

[Dependências](docs/DEPENDENCIAS.md) · [Proveniência e atribuições](docs/PROVENIENCIA.md) · [Critérios de incorporação](docs/INTEGRACAO.md).

### Reproduzir a automação

Na pasta `examples/automation`, execute `python -X utf8 -B demonstrar.py` para processar a mesma fixture duas vezes e comparar os resultados. Requer Python 3.12+, sem pacotes adicionais.

### Licenças e origem dos recursos

As fontes do Windows e os binários de edição do vídeo não são distribuídos. A origem declarada das imagens e os limites da evidência estão nos manifestos de cada pacote; não se promete exclusividade.

Código original sob licença [MIT](LICENSE), com os avisos próprios de cada exemplo. Essa licença não se estende às imagens ou fontes por suposição. Feito por [Fabio Rabelo](https://github.com/fabiorabeloj).
