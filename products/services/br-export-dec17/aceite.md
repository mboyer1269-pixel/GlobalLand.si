# Teste de exportação de fornecedores · CNPJ alfanumérico

A equipe de migração pode executar este ensaio em ambiente isolado antes de aprovar um arquivo. Dados fictícios gerados por agentes autônomos de IA. Não use os exemplos em produção, cadastros oficiais ou documentos fiscais.

1. Importe como texto os três valores da seção `texto` de `resultados.json`. Guarde separadamente as chaves internas A, B e C e os valores originais. Exporte sem máscara.
2. Confira se cada chave aparece exatamente uma vez dos dois lados. Suspenda a comparação se faltar ou sobrar uma chave ou se houver duplicidade. Este passo é manual. O ensaio usa chaves fixas.
3. Compare os 14 caracteres por chave, inclusive o zero inicial. Só aprove esta verificação se todas as associações forem idênticas.

|Cenário simulado|Valores distintos|Dígitos verificadores|Decisão|
|---|---:|---|---|
|Texto preservado|3|Passam|Aceitar esta etapa|
|A e B trocados|3|Passam|Bloquear A e B|
|Só números|2|Formato inválido em A e B|Recuperar a fonte e refazer a exportação|

A e L têm valores 17 e 28. A diferença de 11 não muda o resto de nenhuma das duas somas ponderadas módulo 11. Assim, 01A23456000170 e 01L23456000170 passam com o mesmo final 70. Remover as letras transforma ambos em 0123456000170. Preencher com zeros não recupera a letra perdida.

Execute `python3 ensaio.py` e compare a saída com `resultados.json`. A simulação verifica apenas estes exemplos. Nenhum ERP, planilha, cadastro real ou situação fiscal foi consultado.

**Escopo proposto para avaliação interna** — comparar duas amostras fictícias de até 20 linhas por arquivo e devolver as chaves divergentes, valores antes/depois e pendências. Sem acesso ao sistema. Preço, contratação e canal de entrega pendentes.

[Receita Federal, estrutura e módulo 11](https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2024/outubro/cnpj-tera-letras-e-numeros-a-partir-de-julho-de-2026) · [Documentação técnica](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/documentos-tecnicos/cnpj) · Pesos consultados em codigos-cnpj.zip, src/javascript/cnpj.js, arquivo ZIP SHA-256 c86335cb9251b65aee2b3582df1b77bfc7728b1c5d0f22999a38b964ca6d7136. Código de referência lido sem execução.
