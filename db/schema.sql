-- Сгенерировано tools/gen_ddl.py. Не редактировать вручную: правки вносятся в модель.

CREATE TABLE festival (
    id serial PRIMARY KEY,
    name varchar(200) NOT NULL,
    year smallint NOT NULL,
    start_date date NOT NULL,
    end_date date NOT NULL,
    status varchar(20) NOT NULL DEFAULT 'draft'
);

CREATE TABLE app_user (
    id serial PRIMARY KEY,
    full_name varchar(150) NOT NULL,
    email varchar(120) NOT NULL UNIQUE,
    phone varchar(20),
    institution varchar(200),
    study_group varchar(20),
    role varchar(20) NOT NULL DEFAULT 'participant',
    password_hash varchar(255)
);

CREATE TABLE nomination (
    id serial PRIMARY KEY,
    festival_id int NOT NULL REFERENCES festival(id) ON DELETE CASCADE,
    name varchar(120) NOT NULL,
    genre varchar(60),
    max_duration_sec int NOT NULL,
    max_team_size int
);

CREATE TABLE criterion (
    id serial PRIMARY KEY,
    nomination_id int NOT NULL REFERENCES nomination(id) ON DELETE CASCADE,
    name varchar(120) NOT NULL,
    weight numeric(3,2) NOT NULL,
    max_score smallint NOT NULL DEFAULT 10,
    CHECK (weight > 0 AND weight <= 1)
);

CREATE TABLE team (
    id serial PRIMARY KEY,
    name varchar(150) NOT NULL,
    leader_id int NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
    faculty varchar(120)
);

CREATE TABLE team_member (
    team_id int NOT NULL REFERENCES team(id) ON DELETE CASCADE,
    user_id int NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
    team_role varchar(40),
    PRIMARY KEY (team_id, user_id)
);

CREATE TABLE application (
    id serial PRIMARY KEY,
    nomination_id int NOT NULL REFERENCES nomination(id) ON DELETE CASCADE,
    team_id int NOT NULL REFERENCES team(id) ON DELETE CASCADE,
    title varchar(200) NOT NULL,
    duration_sec int NOT NULL,
    tech_rider text,
    status varchar(20) NOT NULL DEFAULT 'draft',
    submitted_at timestamptz,
    CHECK (status IN ('draft','submitted','on_moderation','revision','approved','scheduled','performed','no_show','rated','finalist','not_passed','awarded','rejected','withdrawn'))
);

CREATE TABLE media_file (
    id serial PRIMARY KEY,
    application_id int NOT NULL REFERENCES application(id) ON DELETE CASCADE,
    file_type varchar(20) NOT NULL,
    storage_url varchar(500) NOT NULL,
    size_kb int
);

CREATE TABLE venue (
    id serial PRIMARY KEY,
    name varchar(120) NOT NULL,
    address varchar(250),
    capacity int
);

CREATE TABLE stage (
    id serial PRIMARY KEY,
    festival_id int NOT NULL REFERENCES festival(id) ON DELETE CASCADE,
    venue_id int NOT NULL REFERENCES venue(id) ON DELETE CASCADE,
    stage_type varchar(20) NOT NULL,
    starts_at timestamptz NOT NULL
);

CREATE TABLE performance (
    id serial PRIMARY KEY,
    application_id int NOT NULL REFERENCES application(id) ON DELETE CASCADE,
    stage_id int NOT NULL REFERENCES stage(id) ON DELETE CASCADE,
    order_no smallint NOT NULL,
    planned_time timestamptz,
    status varchar(20) DEFAULT 'planned'
);

CREATE TABLE jury_assignment (
    id serial PRIMARY KEY,
    stage_id int NOT NULL REFERENCES stage(id) ON DELETE CASCADE,
    user_id int NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
    is_chair boolean NOT NULL DEFAULT false
);

CREATE TABLE score (
    id serial PRIMARY KEY,
    performance_id int NOT NULL REFERENCES performance(id) ON DELETE CASCADE,
    jury_assignment_id int NOT NULL REFERENCES jury_assignment(id) ON DELETE CASCADE,
    criterion_id int NOT NULL REFERENCES criterion(id) ON DELETE CASCADE,
    value numeric(4,2) NOT NULL,
    comment text,
    UNIQUE (performance_id, jury_assignment_id, criterion_id),
    CHECK (value >= 0)
);

CREATE TABLE result (
    id serial PRIMARY KEY,
    application_id int NOT NULL UNIQUE REFERENCES application(id) ON DELETE CASCADE,
    total_score numeric(5,2),
    place smallint,
    award varchar(60)
);

CREATE TABLE ticket (
    id serial PRIMARY KEY,
    stage_id int NOT NULL REFERENCES stage(id) ON DELETE CASCADE,
    guest_email varchar(120) NOT NULL,
    qr_token char(32) NOT NULL UNIQUE,
    status varchar(20) NOT NULL DEFAULT 'issued'
);

CREATE TABLE notification (
    id serial PRIMARY KEY,
    user_id int NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
    channel varchar(10) NOT NULL,
    text text NOT NULL,
    sent_at timestamptz
);

CREATE INDEX ix_nomination_festival_id ON nomination(festival_id);
CREATE INDEX ix_criterion_nomination_id ON criterion(nomination_id);
CREATE INDEX ix_team_leader_id ON team(leader_id);
CREATE INDEX ix_team_member_team_id ON team_member(team_id);
CREATE INDEX ix_team_member_user_id ON team_member(user_id);
CREATE INDEX ix_application_nomination_id ON application(nomination_id);
CREATE INDEX ix_application_team_id ON application(team_id);
CREATE INDEX ix_media_file_application_id ON media_file(application_id);
CREATE INDEX ix_stage_festival_id ON stage(festival_id);
CREATE INDEX ix_stage_venue_id ON stage(venue_id);
CREATE INDEX ix_performance_application_id ON performance(application_id);
CREATE INDEX ix_performance_stage_id ON performance(stage_id);
CREATE INDEX ix_jury_assignment_stage_id ON jury_assignment(stage_id);
CREATE INDEX ix_jury_assignment_user_id ON jury_assignment(user_id);
CREATE INDEX ix_score_performance_id ON score(performance_id);
CREATE INDEX ix_score_jury_assignment_id ON score(jury_assignment_id);
CREATE INDEX ix_score_criterion_id ON score(criterion_id);
CREATE INDEX ix_result_application_id ON result(application_id);
CREATE INDEX ix_ticket_stage_id ON ticket(stage_id);
CREATE INDEX ix_notification_user_id ON notification(user_id);
