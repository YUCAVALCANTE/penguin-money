# Segurança

Encontrou uma falha? Não abra uma issue pública. Use **Security → Report a vulnerability** neste repositório no GitHub (aviso privado).

## O que o jogo faz para se proteger

- **Pouco dado pessoal.** Sem conta, o progresso fica só no navegador (localStorage). A conta é opcional (Google ou GitHub, pelo Supabase) e guarda só o progresso, protegido por RLS: cada pessoa lê e grava apenas o próprio registro. Nenhum valor digitado nos laboratórios é enviado. Sem cookies de rastreamento.
- **Content Security Policy** em todas as páginas: nenhum script ou estilo inline; conexões externas só com o Supabase da Code Fauna.
- **Fontes locais**, sem chamadas a serviços de terceiros.
- **CI só de leitura** (`permissions: contents: read`), com a action de checkout fixada por hash e sem credenciais persistidas.
- **Branch main protegida** por ruleset (`docs/github/ruleset-penguin-money.json`): PR obrigatório, check `conteudo` verde, sem force push e sem exclusão.
