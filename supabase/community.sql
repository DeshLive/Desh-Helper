create extension if not exists pgcrypto with schema extensions;

create table if not exists public.community_profiles (
  user_id bigint primary key,
  nickname text not null,
  avatar_id text not null default 'comet',
  discoverable boolean not null default false,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  constraint community_profiles_nickname_length check (char_length(nickname) between 3 and 20),
  constraint community_profiles_avatar check (avatar_id in ('comet', 'fox', 'cat', 'owl', 'dragon', 'robot', 'star', 'moon'))
);

create unique index if not exists community_profiles_nickname_unique
  on public.community_profiles (lower(nickname));

create table if not exists public.community_friendships (
  user_low bigint not null,
  user_high bigint not null,
  requested_by bigint not null,
  status text not null default 'pending' check (status in ('pending', 'accepted')),
  created_at timestamptz not null default now(),
  primary key (user_low, user_high),
  check (user_low < user_high),
  check (requested_by in (user_low, user_high))
);

create table if not exists public.community_blocks (
  blocker_id bigint not null,
  blocked_id bigint not null,
  created_at timestamptz not null default now(),
  primary key (blocker_id, blocked_id),
  check (blocker_id <> blocked_id)
);

create table if not exists public.community_reports (
  id bigint generated always as identity primary key,
  reporter_id bigint not null,
  reported_id bigint not null,
  reason text not null check (reason in ('spam', 'harassment', 'inappropriate', 'other')),
  created_at timestamptz not null default now(),
  check (reporter_id <> reported_id)
);

create table if not exists public.community_clans (
  id bigint generated always as identity primary key,
  name text not null check (char_length(name) between 3 and 24),
  invite_code text not null unique,
  created_by bigint not null,
  created_at timestamptz not null default now()
);

create table if not exists public.community_clan_members (
  clan_id bigint not null references public.community_clans(id) on delete cascade,
  user_id bigint not null,
  role text not null default 'member' check (role in ('owner', 'member')),
  joined_at timestamptz not null default now(),
  primary key (clan_id, user_id)
);

create table if not exists public.community_quiz_results (
  id bigint generated always as identity primary key,
  user_id bigint not null,
  quiz_id text not null check (quiz_id in ('math', 'geography', 'english', 'desh')),
  points integer not null check (points >= 0),
  max_points integer not null check (max_points > 0 and points <= max_points),
  created_at timestamptz not null default now()
);

create table if not exists public.community_ai_requests (
  id bigint generated always as identity primary key,
  user_id bigint not null,
  requested_at timestamptz not null default now()
);

create index if not exists community_ai_requests_user_time
  on public.community_ai_requests (user_id, requested_at desc);

alter table public.community_profiles enable row level security;
alter table public.community_friendships enable row level security;
alter table public.community_blocks enable row level security;
alter table public.community_reports enable row level security;
alter table public.community_clans enable row level security;
alter table public.community_clan_members enable row level security;
alter table public.community_quiz_results enable row level security;
alter table public.community_ai_requests enable row level security;

create or replace function public.community_action(
  p_actor bigint,
  p_action text,
  p_payload jsonb default '{}'::jsonb
)
returns jsonb
language plpgsql
security definer
set search_path = public, extensions
as $$
declare
  v_target bigint;
  v_low bigint;
  v_high bigint;
  v_clan_id bigint;
  v_code text;
  v_name text;
  v_was_clan_owner boolean;
  v_profile public.community_profiles%rowtype;
begin
  if p_actor is null or p_actor <= 0 then
    raise exception 'Invalid user';
  end if;

  insert into community_profiles (user_id, nickname)
  values (p_actor, 'DESH-' || upper(substr(md5(p_actor::text), 1, 5)))
  on conflict (user_id) do nothing;

  if p_action = 'bootstrap' then
    select * into v_profile from community_profiles where user_id = p_actor;
    return jsonb_build_object(
      'profile', jsonb_build_object(
        'nickname', v_profile.nickname,
        'avatar_id', v_profile.avatar_id,
        'discoverable', v_profile.discoverable,
        'total_points', coalesce((select sum(points) from community_quiz_results where user_id = p_actor), 0),
        'games_played', (select count(*) from community_quiz_results where user_id = p_actor)
      ),
      'friends', coalesce((
        select jsonb_agg(jsonb_build_object('user_id', p.user_id, 'nickname', p.nickname, 'avatar_id', p.avatar_id))
        from community_friendships f
        join community_profiles p on p.user_id = case when f.user_low = p_actor then f.user_high else f.user_low end
        where p_actor in (f.user_low, f.user_high) and f.status = 'accepted'
      ), '[]'::jsonb),
      'incoming', coalesce((
        select jsonb_agg(jsonb_build_object('user_id', p.user_id, 'nickname', p.nickname, 'avatar_id', p.avatar_id))
        from community_friendships f
        join community_profiles p on p.user_id = f.requested_by
        where (f.user_low = p_actor or f.user_high = p_actor)
          and f.status = 'pending' and f.requested_by <> p_actor
      ), '[]'::jsonb),
      'outgoing', coalesce((
        select jsonb_agg(jsonb_build_object('user_id', p.user_id, 'nickname', p.nickname, 'avatar_id', p.avatar_id))
        from community_friendships f
        join community_profiles p on p.user_id = case when f.user_low = p_actor then f.user_high else f.user_low end
        where p_actor in (f.user_low, f.user_high)
          and f.status = 'pending' and f.requested_by = p_actor
      ), '[]'::jsonb),
      'blocked', coalesce((
        select jsonb_agg(jsonb_build_object('user_id', p.user_id, 'nickname', p.nickname, 'avatar_id', p.avatar_id))
        from community_blocks b
        join community_profiles p on p.user_id = b.blocked_id
        where b.blocker_id = p_actor
      ), '[]'::jsonb),
      'clans', coalesce((
        select jsonb_agg(jsonb_build_object(
          'id', c.id, 'name', c.name, 'invite_code', c.invite_code, 'role', m.role,
          'members', (select count(*) from community_clan_members cm where cm.clan_id = c.id)
        ))
        from community_clan_members m join community_clans c on c.id = m.clan_id
        where m.user_id = p_actor
      ), '[]'::jsonb),
      'leaderboard', coalesce((
        select jsonb_agg(r.entry order by r.rank)
        from (
          select jsonb_build_object('rank', ranked.rank, 'nickname', ranked.nickname, 'avatar_id', ranked.avatar_id, 'points', ranked.points) as entry,
                 ranked.rank
          from (
            select row_number() over (order by sum(q.points) desc, p.nickname asc) as rank,
                   p.nickname, p.avatar_id, sum(q.points) as points
            from community_profiles p
            join community_quiz_results q on q.user_id = p.user_id
            where p.discoverable
            group by p.user_id
            order by sum(q.points) desc, p.nickname asc
            limit 50
          ) ranked
        ) r
      ), '[]'::jsonb)
    );
  elsif p_action = 'update_profile' then
    v_name := btrim(p_payload->>'nickname');
    if v_name !~ '^[[:alnum:]_-]{3,20}$'
       or p_payload->>'avatar_id' not in ('comet', 'fox', 'cat', 'owl', 'dragon', 'robot', 'star', 'moon')
       or jsonb_typeof(p_payload->'discoverable') <> 'boolean' then
      raise exception 'Invalid profile';
    end if;
    update community_profiles
      set nickname = v_name, avatar_id = p_payload->>'avatar_id',
          discoverable = (p_payload->>'discoverable')::boolean, updated_at = now()
      where user_id = p_actor;
  elsif p_action = 'search_friend' then
    v_name := btrim(p_payload->>'nickname');
    return jsonb_build_object('results', coalesce((
      select jsonb_agg(jsonb_build_object('user_id', p.user_id, 'nickname', p.nickname, 'avatar_id', p.avatar_id))
      from (
        select cp.* from community_profiles cp
        where lower(cp.nickname) = lower(v_name)
          and cp.user_id <> p_actor and cp.discoverable
          and not exists (select 1 from community_blocks b where (b.blocker_id = p_actor and b.blocked_id = cp.user_id) or (b.blocker_id = cp.user_id and b.blocked_id = p_actor))
        limit 10
      ) p
      where not exists (
        select 1 from community_friendships f
        where f.user_low = least(p_actor, p.user_id) and f.user_high = greatest(p_actor, p.user_id)
      )
    ), '[]'::jsonb));
  elsif p_action in ('friend_request', 'friend_accept', 'friend_decline', 'friend_remove', 'block_user', 'unblock_user', 'report_user') then
    begin
      v_target := (p_payload->>'user_id')::bigint;
    exception when others then
      raise exception 'Invalid user';
    end;
    if v_target is null or v_target = p_actor then raise exception 'Invalid user'; end if;
    v_low := least(p_actor, v_target);
    v_high := greatest(p_actor, v_target);
    if p_action = 'friend_request' then
      if exists (select 1 from community_blocks b where (b.blocker_id = p_actor and b.blocked_id = v_target) or (b.blocker_id = v_target and b.blocked_id = p_actor)) then
        raise exception 'User unavailable';
      end if;
      insert into community_friendships (user_low, user_high, requested_by)
      values (v_low, v_high, p_actor)
      on conflict (user_low, user_high) do nothing;
    elsif p_action = 'friend_accept' then
      update community_friendships set status = 'accepted'
      where user_low = v_low and user_high = v_high and status = 'pending' and requested_by <> p_actor;
      if not found then raise exception 'Request unavailable'; end if;
    elsif p_action in ('friend_decline', 'friend_remove') then
      delete from community_friendships
      where user_low = v_low and user_high = v_high
        and (p_action = 'friend_remove' or (status = 'pending' and requested_by <> p_actor));
    elsif p_action = 'block_user' then
      insert into community_blocks (blocker_id, blocked_id) values (p_actor, v_target)
      on conflict do nothing;
      delete from community_friendships where user_low = v_low and user_high = v_high;
    elsif p_action = 'unblock_user' then
      delete from community_blocks where blocker_id = p_actor and blocked_id = v_target;
    else
      if p_payload->>'reason' not in ('spam', 'harassment', 'inappropriate', 'other') then raise exception 'Invalid report'; end if;
      insert into community_reports (reporter_id, reported_id, reason)
      values (p_actor, v_target, p_payload->>'reason');
    end if;
  elsif p_action = 'create_clan' then
    v_name := btrim(p_payload->>'name');
    if v_name !~ '^[[:alnum:] _-]{3,24}$' then raise exception 'Invalid clan name'; end if;
    v_code := upper(substr(replace(gen_random_uuid()::text, '-', ''), 1, 8));
    insert into community_clans (name, invite_code, created_by)
    values (v_name, v_code, p_actor) returning id into v_clan_id;
    insert into community_clan_members (clan_id, user_id, role) values (v_clan_id, p_actor, 'owner');
  elsif p_action = 'join_clan' then
    v_code := upper(btrim(p_payload->>'invite_code'));
    select id into v_clan_id from community_clans where invite_code = v_code;
    if v_clan_id is null then raise exception 'Clan not found'; end if;
    insert into community_clan_members (clan_id, user_id) values (v_clan_id, p_actor)
    on conflict do nothing;
  elsif p_action = 'leave_clan' then
    begin
      v_clan_id := (p_payload->>'clan_id')::bigint;
    exception when others then
      raise exception 'Invalid clan';
    end;
    select exists (
      select 1 from community_clan_members
      where clan_id = v_clan_id and user_id = p_actor and role = 'owner'
    ) into v_was_clan_owner;
    delete from community_clan_members where clan_id = v_clan_id and user_id = p_actor;
    if not exists (select 1 from community_clan_members where clan_id = v_clan_id) then
      delete from community_clans where id = v_clan_id;
    elsif v_was_clan_owner then
      update community_clan_members set role = 'owner'
      where clan_id = v_clan_id and user_id = (
        select user_id from community_clan_members where clan_id = v_clan_id order by joined_at limit 1
      );
    end if;
  else
    raise exception 'Unknown action';
  end if;

  return public.community_action(p_actor, 'bootstrap', '{}'::jsonb);
end;
$$;

create or replace function public.record_community_quiz_score(
  p_user_id bigint,
  p_quiz_id text,
  p_points integer,
  p_max_points integer
)
returns void
language plpgsql
security definer
set search_path = public
as $$
begin
  if p_user_id is null or p_user_id <= 0
     or p_quiz_id not in ('math', 'geography', 'english', 'desh')
     or p_points < 0 or p_max_points <= 0 or p_points > p_max_points then
    raise exception 'Invalid quiz result';
  end if;
  insert into community_profiles (user_id, nickname)
  values (p_user_id, 'DESH-' || upper(substr(md5(p_user_id::text), 1, 5)))
  on conflict (user_id) do nothing;
  insert into community_quiz_results (user_id, quiz_id, points, max_points)
  values (p_user_id, p_quiz_id, p_points, p_max_points);
end;
$$;

create or replace function public.allow_community_ai_request(p_user_id bigint)
returns boolean
language plpgsql
security definer
set search_path = public
as $$
declare
  v_minute_count integer;
  v_day_count integer;
begin
  if p_user_id is null or p_user_id <= 0 then
    raise exception 'Invalid user';
  end if;

  perform pg_advisory_xact_lock(p_user_id);
  select count(*) filter (where requested_at >= now() - interval '1 minute'),
         count(*)
    into v_minute_count, v_day_count
    from community_ai_requests
    where user_id = p_user_id
      and requested_at >= now() - interval '1 day';

  if v_minute_count >= 8 or v_day_count >= 100 then
    return false;
  end if;

  insert into community_ai_requests (user_id) values (p_user_id);
  delete from community_ai_requests
    where user_id = p_user_id and requested_at < now() - interval '1 day';
  return true;
end;
$$;

revoke all on function public.community_action(bigint, text, jsonb) from public, anon, authenticated;
revoke all on function public.record_community_quiz_score(bigint, text, integer, integer) from public, anon, authenticated;
revoke all on function public.allow_community_ai_request(bigint) from public, anon, authenticated;
grant execute on function public.community_action(bigint, text, jsonb) to service_role;
grant execute on function public.record_community_quiz_score(bigint, text, integer, integer) to service_role;
grant execute on function public.allow_community_ai_request(bigint) to service_role;
