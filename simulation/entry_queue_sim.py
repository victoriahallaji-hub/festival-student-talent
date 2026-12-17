"""Имитационная (симуляционная) модель входа зрителей на гала-концерт.
Сравнение AS-IS (проверка по бумажным спискам) и TO-BE (сканирование QR-билета в АИС «СтудФест»).
Модель: многоканальная СМО M(t)/G/c с FIFO-очередью, дискретно-событийная симуляция."""
import random, statistics, json, sys

def arrivals(n_guests, window_min, rng):
    # Интенсивность растёт к началу концерта: время прихода ~ треугольное распределение
    return sorted(rng.triangular(0, window_min*60, window_min*60*0.8) for _ in range(n_guests))

def simulate(arr, servers, svc, rng):
    free = [0.0]*servers
    waits, finish = [], []
    for t in arr:
        i = min(range(servers), key=lambda k: free[k])
        start = max(t, free[i])
        s = svc(rng)
        free[i] = start + s
        waits.append(start - t); finish.append(start + s)
    return waits, finish

def queue_profile(arr, waits, step=30, horizon=3600):
    starts = [a+w for a, w in zip(arr, waits)]
    return [sum(1 for a, s in zip(arr, starts) if a <= t < s) for t in range(0, horizon, step)]

# сценарий: (число контролёров, закон времени обслуживания одного гостя, с)
SCEN = {
    'AS-IS: бумажные списки': (4, lambda r: r.uniform(10, 22)),
    'TO-BE: QR-билет': (2, lambda r: r.uniform(3, 7)),
}
N, WINDOW, START = 600, 40, 40*60
if __name__ == '__main__':
    res = {}
    for name, (servers, svc) in SCEN.items():
        mw, p5, late, mq = [], [], [], []
        for rep in range(300):
            rng = random.Random(rep)
            arr = arrivals(N, WINDOW, rng)
            w, f = simulate(arr, servers, svc, rng)
            mw.append(statistics.mean(w)/60); p5.append(sum(x > 300 for x in w)/N*100)
            late.append(sum(x > START for x in f)); mq.append(max(queue_profile(arr, w)))
        rng = random.Random(0); arr = arrivals(N, WINDOW, rng); w, _ = simulate(arr, servers, svc, rng)
        res[name] = dict(mean_wait_min=statistics.mean(mw), share_wait_gt5=statistics.mean(p5),
                         late_after_start=statistics.mean(late), max_queue=statistics.mean(mq),
                         profile=queue_profile(arr, w))
    json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else 'sim_result.json', 'w'), ensure_ascii=False, indent=1)
    for k, v in res.items():
        print(k, {a: round(b, 2) for a, b in v.items() if a != 'profile'})
