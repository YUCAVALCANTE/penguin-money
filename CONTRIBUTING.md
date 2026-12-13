# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conteúdo, tradução, acessibilidade, ideia de missão).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`.
3. Missões ficam em `ferramentas/gerar_missoes.py`; a ementa em `ferramentas/conteudo.py`. Depois de editar, rode `python3 ferramentas/gerar_missoes.py`, `python3 ferramentas/gerar_pagina.py` e `python3 ferramentas/gerar_aulas.py`.
4. Rode os testes (`testes/e2e.js`, `testes/jogo.mjs` e `testes/acessibilidade.mjs`) com o site servido localmente. O check `conteudo` do CI precisa passar.

Regras de conteúdo: todo texto em português e inglês; moeda e empresas sempre fictícias (austral, ₳; Porto Austral); nenhuma recomendação de produto, fornecedor real ou aconselhamento pessoal; regras de país (Brasil e outros) sempre com fonte oficial e data de vigência; toda conta das missões conferida pela `js/jogo/logica.js`; todo gráfico com tabela alternativa; cor nunca como único sinal; linguagem simples. O currículo segue o GDD do Penguin.money no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
