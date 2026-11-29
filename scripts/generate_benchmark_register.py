"""Preserve audited historical values; does not run the analytical pipeline."""
import argparse, csv, json, hashlib, subprocess
from pathlib import Path
COMMIT='b21f7ed06ae302ea902a1b06410494cb70db5feb'
TAG='milestone4-pre-correction-2026-11-29'
rows=[]
def add(period, nb, category, source, context, values, unit='count', rule='historical comparison', notes=''):
    for metric,value in values.items():
        rows.append(dict(benchmark_id=f'B{len(rows)+1:04d}',milestone=period,notebook_id=nb,category=category,metric_name=metric,reference_value=value,unit=unit,scenario=context,source_artifact=source,reference_commit=COMMIT if period=='M4_PRE_CORRECTION' else '',verification_status='audit transcription; tagged artifact reconciliation pending' if period=='M4_PRE_CORRECTION' else 'reported historical value',comparison_rule=rule,notes=notes))
M2='M2_EDA'; M3='M3_TECHNICAL'; M4='M4_PRE_CORRECTION'
S2='CIND820-TMU_Muange_Wendo_Architecture_and_Data_Audit.docx'; S3='CIND820_500468016_Wendo_Muange_Milestone_3_Technical_Analysis.pdf'
add(M2,'08–09','census',S2,'150 tracts',{'tracts':150,'high_growth':38,'other_growth':112})
add(M2,'09','census',S2,'G75',{'growth_cutoff':6.78},'percent',notes='Rounded in report')
for date,vals in [('2026-06-30',(29,3649,170909)),('2026-07-04',(29,2925,132244)),('2026-07-05',(28,2396,109940))]: add(M2,'03','service',S2,date,dict(zip(['routes','trips','scheduled_arrivals'],vals)))
add(M2,'08','correlation',S2,'Spearman',dict(zip(['total_vs_occupied_dwellings','population_2016_vs_2021','population_2021_vs_occupied','population_2021_vs_total','area_vs_density','growth_vs_total','growth_vs_occupied','growth_vs_density','growth_vs_population_2021'],[.989,.957,.907,.875,-.836,.210,.168,.103,.094])),'coefficient')
add(M3,'12','screening',S3,'population only',{'tracts':150,'gaps':11,'high_growth_higher_access':27,'lower_growth_low_access':43,'other':69,'insufficient':0,'stable_gaps':10,'sensitive_gaps':1,'access_cutoff':0})
metrics=['balanced_accuracy','precision','recall','f1','average_precision']
for model,cv,ho,cm in [('Dummy',[.5,0,0,0,.071146],[.5,0,0,0,.078947],[35,0,3,0]),('Logistic regression',[.827857,.418571,.8,.511111,.667460],[.971429,.6,1,.75,.477778],[33,2,0,3]),('Random forest',[.780714,.633333,.6,.593333,.673333],[.485714,0,0,0,.268519],[34,1,3,0])]:
    for stage,vals in [('training CV',cv),('holdout',ho)]: add(M3,'13','model',S3,model+' | '+stage,dict(zip(metrics,vals)),'score',notes='Full-cohort target thresholds; historical only')
    add(M3,'13','confusion',S3,model+' | holdout',dict(zip(['TN','FP','FN','TP'],cm)))
for g,ba,f1 in [(3,.899335,.484982),(4,.714868,.323864),(5,.681142,.309975)]: add(M3,'13','spatial CV',S3,f'LR | {g} groups',{'balanced_accuracy':ba,'f1':f1},'score')
add(M4,'02','inventory','02_gtfs_data_validation notebook','merged feed',dict(zip(['stops','routes','trips','stop_times','calendar','calendar_dates','feed_info'],[2381,80,24145,1058663,54,547,1])),rule='exact if source unchanged')
add(M4,'02','calendar','02_gtfs_data_validation notebook','merged feed',{'additions':541,'removals':6,'affected_trips':6017,'reconciled_trips':5907,'unresolved_trips':110,'potentially_eligible_trips':24035})
for date,v in [('2026-07-07',[3719,171683,32,2318,63,.5476,.4955]),('2026-10-20',[4097,187764,31,2292,89,.6017,.5375])]:
    add(M4,'03','seasonal EDA','03_gtfs_exploratory_analysis notebook',date,dict(zip(['trips','events','routes','served_stops','unserved_stops'],v[:5])))
    add(M4,'03','correlation','03_gtfs_exploratory_analysis notebook',date,dict(zip(['spearman_all','spearman_served'],v[5:])),'coefficient')
add(M4,'04','service','04_gtfs_cleaning_transformation notebook','2026-11-03',{'trips':4097,'routes':31,'events':187764,'boardable':183362,'other_pickup':4402,'boarding_stops':2291,'nonboarding_stops':90,'checks':39,'failed_checks':0},rule='exact if inputs and definitions unchanged')
add(M4,'05','accessibility','05_gtfs_spatial_accessibility notebook','400 m | 2026-11-03',{'tracts':150,'tract_stop_pairs':696,'distinct_stops':642,'tracts_with_nearby_stops':99,'tracts_without_nearby_stops':51,'positive_boardable_tracts':96,'zero_boardable_tracts':54,'zero_coverage_tracts':8})
add(M4,'05','coverage','05_gtfs_spatial_accessibility notebook','400 m',{'mean_coverage':74.43,'median_coverage':89.27},'percent',notes='Rounded audit values')
for year,v in [(2016,[536917,222918,211596,11322]),(2021,[569353,233564,222807,10757])]: add(M4,'09','demographics','09_population_growth_analysis notebook',str(year),dict(zip(['population','total_dwellings','occupied_dwellings','unoccupied_dwellings'],v)),rule='exact if cohort and sources unchanged',notes='Analytical cohort, not official municipal totals')
add(M4,'09','growth','09_population_growth_analysis notebook','2016–2021',{'population_growth':6.04,'total_dwelling_growth':4.78,'occupied_dwelling_growth':5.30},'percent')
add(M4,'07–09','validation','07–09 census notebooks','150 tracts',{'tracts':150,'valid_counts':900,'valid_population_growth':150,'valid_total_dwelling_growth':149,'valid_occupied_dwelling_growth':149,'flag_0':131,'flag_1':19,'high_population':38,'high_dwelling':38,'high_either':51,'high_both':25})
add(M4,'11','integration','11_census_transit_integration notebook','primary',{'tracts':150,'duplicate_CTUID':0,'unmatched_tracts':0,'median_departures':139,'maximum_departures':4041})
add(M4,'11','integration','11_census_transit_integration notebook','primary',{'mean_departures':438.933},'departures')
add(M4,'11','integration','11_census_transit_integration notebook','primary',{'median_nearest_stop':279.946},'metres')
add(M4,'12','threshold','12_baseline_model_development_evaluation notebook','G75',{'population_cutoff':6.783626544140938,'dwelling_cutoff':4.272683629380701},'percent')
add(M4,'12','screening','12_baseline_model_development_evaluation notebook','expanded',{'access_cutoff':0,'historical_gaps':11,'expanded_gaps':14,'retained':11,'new':3,'lost':0,'stable':12,'sensitive':2,'min_scenario_gaps':12,'max_scenario_gaps':16,'zero_coverage':3,'limited_coverage':4,'mixed_evidence':7})
for model,cv,ho,cm,eff in [('Dummy',[.5,0,0,0,.0893],[.5,0,0,0,.1053],[34,0,4,0],[7.68,1.495,49.0039,1.4229]),('Logistic regression',[.8967,.56,.9,.6219,.8067],[.5221,.125,.25,.1667,.2639],[27,7,3,1],[19.6186,2.2836,56.7979,2.2666]),('Random forest',[.7757,.6333,.6,.56,.865],[.4412,0,0,0,.252],[30,4,4,0],[1346.6621,42.6332,451.0752,373.2207])]:
    for stage,v in [('training CV',cv),('holdout',ho)]: add(M4,'13','model','13_machine_learning_model notebook',model+' | '+stage,dict(zip(metrics,v)),'score',notes='Historical full-cohort labels; not leakage-controlled')
    add(M4,'13','confusion','13_machine_learning_model notebook',model+' | holdout',dict(zip(['TN','FP','FN','TP'],cm)))
    add(M4,'13','efficiency','13_machine_learning_model notebook',model,dict(zip(['median_fit','median_prediction'],eff[:2])),'ms',rule='comparative only')
    add(M4,'13','efficiency','13_machine_learning_model notebook',model,dict(zip(['peak_python_fit_memory','serialized_size'],eff[2:])),'KiB',rule='comparative only')
NOTES='''# Analytical benchmark notes\n\nHistorical transcription, not a new analytical run. M2 and M3 are reported results; M4 values are from Phase 2 saved-output audits, with tagged artifact reconciliation pending. The commit is a preservation reference, not proof that each value was generated at that commit.\n\n- Preserve M2 June 30, M4 July 7 and October 20 EDA, and November 3 primary service separately. Scheduled events are not regular boardable departures.\n- Exclude the unvalidated M2 GTFS correlation of 0.616 from accepted benchmarks.\n- M3 uses population-only labels; M4 expands to population or dwelling growth. Both historical ML experiments use full-cohort reference thresholds. Their metrics are not independent future-demand predictions.\n- Historical M4 champion: random forest by training CV average precision. Reassess prospectively.\n- Exact counts are regression checks only when source, cohort and definitions are unchanged. Rounded values require precision-aware comparison; timings are comparative, not equality tests.\n- Preserve undefined dwelling growth and adjustment flags. Do not infer flag code meanings.\n- Final results must be stored separately; do not overwrite this historical register.\n'''
def main():
    p=argparse.ArgumentParser(); p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]); args=p.parse_args(); root=args.root.resolve(); docs=root/'docs'; docs.mkdir(parents=True,exist_ok=True)
    names=['analytical_benchmark_register.csv','benchmark_reference_manifest.json','analytical_benchmark_notes.md']; paths=[docs/n for n in names]
    if any(x.exists() for x in paths): raise SystemExit('Refusing to overwrite existing benchmark documentation. Preserve existing files first.')
    assert len({r['benchmark_id'] for r in rows})==len(rows)
    assert len({(r['milestone'],r['category'],r['scenario'],r['metric_name']) for r in rows})==len(rows)
    assert all(all(r[k] != '' for k in ['metric_name','reference_value','source_artifact','unit']) for r in rows)
    with paths[0].open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    paths[2].write_text(NOTES,encoding='utf-8',newline='\n')
    with paths[0].open(encoding='utf-8',newline='') as f: assert len(list(csv.DictReader(f)))==len(rows)
    manifest={'reference_commit':COMMIT,'reference_tag':TAG,'reference_date':'2026-11-29','status':'historical transcription; source reconciliation pending','row_count':len(rows),'counts_by_milestone':{m:sum(r['milestone']==m for r in rows) for m in [M2,M3,M4]},'sha256':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [paths[0],paths[2]]}}
    paths[1].write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n'); print(json.dumps(manifest,indent=2))
if __name__=='__main__': main()
