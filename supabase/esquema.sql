-- Penguin.money: tabela do progresso na nuvem, no mesmo projeto Supabase dos outros jogos da Code Fauna
-- (a conta é a mesma; cada jogo guarda o próprio progresso numa tabela).
-- Rode no SQL Editor do Supabase (New query -> cole -> Run). Pode rodar de novo sem problema.

------------------------------------------------------------------------------------------
-- 1. Progresso de quem entra com Google, GitHub ou Microsoft (cada pessoa só lê e grava a própria linha)
------------------------------------------------------------------------------------------
create table if not exists public.progresso_money (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  dados      jsonb not null default '{}'::jsonb,
  atualizado timestamptz not null default now()
);
-- limite de tamanho: o progresso das missões, com previsões, erros recentes e revisão, cabe com folga em 200 KB
alter table public.progresso_money drop constraint if exists progresso_money_tamanho;
alter table public.progresso_money add constraint progresso_money_tamanho check (pg_column_size(dados) < 200000);

-- o projeto não dá permissão automática a tabela nova: o grant é explícito, além das regras de linha
grant select, insert, update, delete on public.progresso_money to authenticated;
alter table public.progresso_money enable row level security;

drop policy if exists "ler o proprio progresso" on public.progresso_money;
create policy "ler o proprio progresso" on public.progresso_money
  for select to authenticated using (auth.uid() = user_id);
drop policy if exists "criar o proprio progresso" on public.progresso_money;
create policy "criar o proprio progresso" on public.progresso_money
  for insert to authenticated with check (auth.uid() = user_id);
drop policy if exists "atualizar o proprio progresso" on public.progresso_money;
create policy "atualizar o proprio progresso" on public.progresso_money
  for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
drop policy if exists "apagar o proprio progresso" on public.progresso_money;
create policy "apagar o proprio progresso" on public.progresso_money
  for delete to authenticated using (auth.uid() = user_id);

------------------------------------------------------------------------------------------
-- 2. Apagar a própria conta: a mesma função dos outros jogos (idêntica, pode rodar de novo).
--    O progresso de todos os jogos e os certificados somem junto (on delete cascade).
------------------------------------------------------------------------------------------
create or replace function public.apagar_minha_conta()
returns void language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then
    raise exception 'é preciso estar logado';
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;
revoke all on function public.apagar_minha_conta() from public, anon;
grant execute on function public.apagar_minha_conta() to authenticated;

------------------------------------------------------------------------------------------
-- 3. Certificado com código (base comum do hub, docs/certificados.md). As tabelas e funções já existem
--    (code-fauna-tudo.sql). O Penguin.money guarda as missões como objeto { id: { concluida: true, ... } }
--    em dados.missoes; o curso fecha com as 8 missões do MVP (mundos 01 a 04). Ao acrescentar missões, suba o mínimo.
------------------------------------------------------------------------------------------
-- O check de certificado_cursos.tabela só aceita tabelas conhecidas. Em vez de reescrever a lista (outros jogos
-- entram ao mesmo tempo), lê a lista atual do próprio check e acrescenta progresso_money, se faltar.
do $$
declare
  def  text;
  vals text[];
begin
  select pg_get_constraintdef(c.oid) into def from pg_constraint c
   where c.conrelid = 'public.certificado_cursos'::regclass and c.conname = 'certificado_cursos_tabela_check';
  vals := coalesce(array(select (regexp_matches(coalesce(def, ''), '''([a-z_]+)''', 'g'))[1]), '{}');
  if cardinality(vals) = 0 then
    vals := array['progresso', 'progresso_web', 'progresso_sepia', 'progresso_rs', 'progresso_sql', 'progresso_flow', 'progresso_sec',
                  'progresso_net', 'progresso_sh', 'progresso_math', 'progresso_ux', 'progresso_stat', 'progresso_alg', 'progresso_sys'];
  end if;
  if not ('progresso_money' = any(vals)) then vals := vals || 'progresso_money'::text; end if;
  alter table public.certificado_cursos drop constraint if exists certificado_cursos_tabela_check;
  execute format('alter table public.certificado_cursos add constraint certificado_cursos_tabela_check check (tabela in (%s))',
                 (select string_agg(quote_literal(v), ', ') from unnest(vals) v));
end;
$$;
insert into public.certificado_cursos (jogo, sigla, curso_pt, curso_en, tabela, chave, campo_ok, minimo)
values ('money', 'PMN', 'Penguin.money · Educação financeira', 'Penguin.money · Personal finance', 'progresso_money', 'missoes', 'concluida', 8)
on conflict (jogo) do update set curso_pt = excluded.curso_pt, curso_en = excluded.curso_en,
  tabela = excluded.tabela, chave = excluded.chave, campo_ok = excluded.campo_ok, minimo = excluded.minimo;

------------------------------------------------------------------------------------------
-- 4. Métricas anônimas: a tabela eventos passa a aceitar jogo = 'money' (lendo a lista atual do check,
--    como acima). Nunca se grava o que a pessoa digita, só eventos (missão aberta, etapa concluída, erro de tipo X).
------------------------------------------------------------------------------------------
do $$
declare
  def  text;
  vals text[];
begin
  select pg_get_constraintdef(c.oid) into def from pg_constraint c
   where c.conrelid = 'public.eventos'::regclass and c.conname in ('eventos_jogo', 'eventos_jogo_check') limit 1;
  vals := coalesce(array(select (regexp_matches(coalesce(def, ''), '''([a-z_]+)''', 'g'))[1]), '{}');
  if cardinality(vals) = 0 then
    vals := array['py', 'web', 'lab', 'rs', 'sql', 'flow', 'sec', 'net', 'sh', 'math', 'ux', 'stat', 'alg', 'sys'];
  end if;
  if not ('money' = any(vals)) then vals := vals || 'money'::text; end if;
  alter table public.eventos drop constraint if exists eventos_jogo;
  alter table public.eventos drop constraint if exists eventos_jogo_check;
  execute format('alter table public.eventos add constraint eventos_jogo check (jogo in (%s))',
                 (select string_agg(quote_literal(v), ', ') from unnest(vals) v));
end;
$$;
