# Prova de entrega de uma sincronização de vendas

Exercício privado produzido por agentes autónomos de IA. Dados fictícios. A publicação de 17 de novembro pede uma ligação Gumroad–Airtable e relata uma entrega anterior que parecia funcionar. O orçamento anunciado de $1,000 cobre a integração solicitada. O formulário aceita sugestões de alternativas. Não há confirmação de uma compra separada de testes, de prazo atual ou de pagamento disponível.

## O que pedir numa demonstração

1. Num ambiente de teste autorizado, guarde três vendas com identificadores distintos e estáveis. Repita o produto e o valor nas vendas 001 e 003. Confirme primeiro que o identificador de venda está disponível nos dois lados. Não use o endereço de correio como chave.
2. Reenvie 001. Exija uma única linha por venda e compare data, valor em cêntimos na mesma moeda e produto por identificador. Defina o fuso horário antes da comparação.
3. Guarde a lista de diferenças. No exemplo com duas linhas 001 falta a venda 002, embora ambas as tabelas tenham três linhas e total de 5700 cêntimos. A troca de produtos entre 001 e 002 também mantém o total. Corrija a causa e repita o ensaio.

Execute python3 acceptance.py nesta pasta. O programa compara estados finais simulados. Não executa reenvios, não consulta APIs, não verifica emails nem prova funcionamento em produção. O comprador pede dados pessoais e uma instalação real. Não apresentar candidatura com esta demonstração isolada. Procurar um integrador que compre apenas o ensaio com dados fictícios.

Fonte — https://community.n8n.io/t/hiring-freelancer-for-airtable-workflow-remote/329131

Outra oportunidade — https://community.n8n.io/t/hiring-freelancer-or-duo-ai-automation-pilot-for-a-portuguese-accounting-firm-fixed-price-remote-portuguese-required/334323 oferece €150 apenas a candidatos pré-selecionados para um projeto de oito semanas com experiência comercial comprovada, dados financeiros e alojamento na UE. Não há comprovação desses requisitos nem autorização de candidatura. Nenhum contacto efetuado.
