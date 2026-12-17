"""Генератор кода: строит DDL-скрипт PostgreSQL по декларативной модели данных АИС «СтудФест».
Модель (MODEL) — единый источник истины, синхронизированный с ER-диаграммой docs/diagrams/06_er.mmd."""
MODEL = {
 'festival':   [('id','serial PK'),('name','varchar(200) NN'),('year','smallint NN'),('start_date','date NN'),('end_date','date NN'),('status',"varchar(20) NN DEF 'draft'")],
 'app_user':   [('id','serial PK'),('full_name','varchar(150) NN'),('email','varchar(120) NN UQ'),('phone','varchar(20)'),('institution','varchar(200)'),('study_group','varchar(20)'),('role',"varchar(20) NN DEF 'participant'"),('password_hash','varchar(255)')],
 'nomination': [('id','serial PK'),('festival_id','int NN FK festival'),('name','varchar(120) NN'),('genre','varchar(60)'),('max_duration_sec','int NN'),('max_team_size','int')],
 'criterion':  [('id','serial PK'),('nomination_id','int NN FK nomination'),('name','varchar(120) NN'),('weight','numeric(3,2) NN'),('max_score','smallint NN DEF 10')],
 'team':       [('id','serial PK'),('name','varchar(150) NN'),('leader_id','int NN FK app_user'),('faculty','varchar(120)')],
 'team_member':[('team_id','int NN FK team'),('user_id','int NN FK app_user'),('team_role','varchar(40)')],
 'application':[('id','serial PK'),('nomination_id','int NN FK nomination'),('team_id','int NN FK team'),('title','varchar(200) NN'),('duration_sec','int NN'),('tech_rider','text'),('status',"varchar(20) NN DEF 'draft'"),('submitted_at','timestamptz')],
 'media_file': [('id','serial PK'),('application_id','int NN FK application'),('file_type','varchar(20) NN'),('storage_url','varchar(500) NN'),('size_kb','int')],
 'venue':      [('id','serial PK'),('name','varchar(120) NN'),('address','varchar(250)'),('capacity','int')],
 'stage':      [('id','serial PK'),('festival_id','int NN FK festival'),('venue_id','int NN FK venue'),('stage_type','varchar(20) NN'),('starts_at','timestamptz NN')],
 'performance':[('id','serial PK'),('application_id','int NN FK application'),('stage_id','int NN FK stage'),('order_no','smallint NN'),('planned_time','timestamptz'),('status',"varchar(20) DEF 'planned'")],
 'jury_assignment':[('id','serial PK'),('stage_id','int NN FK stage'),('user_id','int NN FK app_user'),('is_chair','boolean NN DEF false')],
 'score':      [('id','serial PK'),('performance_id','int NN FK performance'),('jury_assignment_id','int NN FK jury_assignment'),('criterion_id','int NN FK criterion'),('value','numeric(4,2) NN'),('comment','text')],
 'result':     [('id','serial PK'),('application_id','int NN UQ FK application'),('total_score','numeric(5,2)'),('place','smallint'),('award','varchar(60)')],
 'ticket':     [('id','serial PK'),('stage_id','int NN FK stage'),('guest_email','varchar(120) NN'),('qr_token','char(32) NN UQ'),('status',"varchar(20) NN DEF 'issued'")],
 'notification':[('id','serial PK'),('user_id','int NN FK app_user'),('channel','varchar(10) NN'),('text','text NN'),('sent_at','timestamptz')],
}
EXTRA = {
 'team_member': ['PRIMARY KEY (team_id, user_id)'],
 'score': ['UNIQUE (performance_id, jury_assignment_id, criterion_id)', 'CHECK (value >= 0)'],
 'criterion': ['CHECK (weight > 0 AND weight <= 1)'],
 'application': ["CHECK (status IN ('draft','submitted','on_moderation','revision','approved','scheduled','performed','no_show','rated','finalist','not_passed','awarded','rejected','withdrawn'))"],
}

def column(name, spec):
    t = spec.split()
    sql = [name, 'serial' if t[0] == 'serial' else t[0]]
    if 'PK' in t: sql.append('PRIMARY KEY')
    if 'NN' in t: sql.append('NOT NULL')
    if 'UQ' in t: sql.append('UNIQUE')
    if 'DEF' in t: sql.append('DEFAULT ' + t[t.index('DEF') + 1])
    if 'FK' in t: sql.append(f"REFERENCES {t[t.index('FK') + 1]}(id) ON DELETE CASCADE")
    return '    ' + ' '.join(sql)

def generate():
    out = ['-- Сгенерировано tools/gen_ddl.py. Не редактировать вручную: правки вносятся в модель.', '']
    for table, cols in MODEL.items():
        lines = [column(n, s) for n, s in cols] + ['    ' + c for c in EXTRA.get(table, [])]
        out.append(f'CREATE TABLE {table} (\n' + ',\n'.join(lines) + '\n);\n')
    for table, cols in MODEL.items():
        for n, s in cols:
            if ' FK ' in f' {s} ':
                out.append(f'CREATE INDEX ix_{table}_{n} ON {table}({n});')
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    import sys
    open(sys.argv[1] if len(sys.argv) > 1 else 'db/schema.sql', 'w', encoding='utf-8').write(generate())
