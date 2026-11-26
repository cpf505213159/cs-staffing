# -*- coding: utf-8 -*-
import json, pathlib, sys
try:
    import json, pathlib, pandas as pd
    ROOT=pathlib.Path(__file__).resolve().parents[1]; m={}
    d=pd.read_csv(ROOT/"data/real/call_center_calls.csv",parse_dates=["call_timestamp"])
    d["hour"]=d.call_timestamp.dt.hour
    hc=d.groupby("hour").size()
    m["calls"]=int(len(d)); m["peak_hour"]=int(hc.idxmax()); m["peak_calls"]=int(hc.max())
    m["avg_handle_min"]=round(float(d.handle_time_minutes.mean()),2)
    m["avg_hold_sec"]=round(float(d.hold_time_seconds.mean()),1)
    m["csat_mean"]=round(float(pd.to_numeric(d.csat_score,errors="coerce").mean()),2)
    m["fcr_rate"]=round(float((d.is_first_call_resolution==True).mean()),4)
    m["agents_needed_peak"]=int(round(hc.max()/(60/max(d.handle_time_minutes.mean(),1e-6))))
    print(json.dumps(m,ensure_ascii=False,indent=2))
    _root=pathlib.Path(__file__).resolve().parents[1]
    (_root/'outputs').mkdir(exist_ok=True)
    (_root/'reports').mkdir(exist_ok=True)
    (_root/'outputs/real_metrics.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
    NOTES='''# 真实公开数据集分析概览\n\n本仓库附带真实公开数据集（见 data/real/SOURCES.md），运行 `python src/real_data_analysis.py` 复现以下真实数据统计：\n\n```json\n'+json.dumps(m,ensure_ascii=False,indent=2)+'\n```\n\n> data/ 与 outputs/metrics.json 的主结果为脱敏/仿真案例，用于稳定演示方法；本文件使用公开真实数据集验证方法可运行。'''
    (_root/'reports/real-data-notes.md').write_text(NOTES,encoding='utf-8')
    print(json.dumps(m,ensure_ascii=False,indent=2))
except Exception as e:
    print('REAL_ANALYSIS_ERROR', type(e).__name__, e); sys.exit(1)
