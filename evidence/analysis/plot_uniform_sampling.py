"""Presentation-only P0 updates from frozen exports; no inference or source execution."""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
import argparse,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from figure_style import apply_style

p=argparse.ArgumentParser();p.add_argument('--data-dir',type=Path,default=Path(__file__).resolve().parent/'data');p.add_argument('--output-dir',type=Path,default=Path(__file__).resolve().parent/'generated');args=p.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
a=json.loads((args.data_dir/'uniform_sampling_result.json').read_text());r=a['joint_uniform_reference']['lower'];counts=defaultdict(F)
for row in r['distribution']:counts[row['detections']]+=F(row['exact_probability'])
assert sum(counts.values())==1
mean=sum(k*v for k,v in counts.items());tail=sum(v for k,v in counts.items() if k>=5)
assert abs(float(mean)-r['expected_target_detections'])<1e-12
assert abs(float(tail)-r['probability_detections_at_least_C5'])<1e-12
apply_style(body_size=10,title_size=10)
fig=plt.figure(figsize=(7.1,3.1));gs=fig.add_gridspec(1,3,width_ratios=[1,1,.25],left=.075,right=.99,bottom=.25,top=.74,wspace=.60)
left=fig.add_subplot(gs[0]);right=fig.add_subplot(gs[1]);numbers=fig.add_subplot(gs[2]);numbers.axis('off')
orange='#BC702B';teal='#236E7C';gray='#A3B5BD'
left.bar(range(7),[100*float(counts[i]) for i in range(7)],width=.72,color=[orange if i>=5 else gray for i in range(7)],zorder=3)
left.axvline(5,color=orange,ls='--',lw=1.3,zorder=4)
left.set(xticks=range(7),xlim=(-.6,6.6),ylim=(0,50),yticks=[0,10,20,30,40,50],xlabel='Targets detected (K), out of six',ylabel='Probability (%)');left.grid(axis='y',color='#E6EBEE',lw=.6,zorder=0)
fig.text(.075,.96,'(a) Random eight-input subsets',fontsize=10,va='top',weight='bold')
fig.text(.075,.85,f'Mean: {float(mean):.2f}; P(K ≥ 5): {100*float(tail):.2f}%\nP(macro ≥ 75%): {100*r["probability_macro_at_least_C75"]:.2f}%',fontsize=9.5,va='top')
fig.text(.53,.96,'(b) Per-target detection probability',fontsize=10,va='top',weight='bold')
fig.text(.53,.87,'Conditional sampling reference',fontsize=8,va='top',color='#555555')
for i,d in enumerate(a['target_densities']):
 lo,hi=d['uniform8_detection_probability_interval'];assert lo==hi
 right.plot([0,100*lo],[i,i],color='#BAC8CE',lw=1.5,zorder=1)
 right.scatter([100*lo],[i],s=32,facecolors=teal if d['C_detected'] else 'white',edgecolors=teal,zorder=3)
 numbers.text(.5,i,f"{d['definite_failure_IDs']}/{d['N_input_IDs']}",va='center',ha='center',fontsize=10.5)
right.set(yticks=range(6),yticklabels=[d['artifact_id'].split('/')[1].replace('HumanEval_','HE')+'/'+d['artifact_id'].split('/')[-1] for d in a['target_densities']],xlim=(-3,103),xticks=[0,25,50,75,100],ylim=(5.6,-.6),xlabel='Uniform-eight detection (%)');right.grid(axis='x',color='#E6EBEE',lw=.6);numbers.set(ylim=(5.6,-.6),xlim=(0,1));numbers.text(.5,1.18,'Failing / total\ninputs',transform=numbers.transAxes,ha='center',va='top',fontsize=9)
fig.text(.075,.045,'Dashed line: C detects 5 targets',fontsize=10.5)
right.legend(handles=[Line2D([],[],marker='o',ls='',color=teal,label='C detects'),Line2D([],[],marker='o',ls='',markerfacecolor='white',color=teal,label='C misses')],loc='upper left',bbox_to_anchor=(-.02,-.36),ncol=2,fontsize=10,frameon=False,handletextpad=.3,columnspacing=1)
fig.canvas.draw()
renderer=fig.canvas.get_renderer()
summary_box=next(t for t in fig.texts if t.get_text().startswith('Mean:')).get_window_extent(renderer)
assert summary_box.y0 > left.get_window_extent(renderer).y1, 'Tail annotation enters data area'
header_box=numbers.texts[-1].get_window_extent(renderer)
assert all(not header_box.overlaps(t.get_window_extent(renderer)) for t in numbers.texts[:-1]), 'Count header overlaps values'
assert not fig.texts[0].get_window_extent(renderer).overlaps(fig.texts[2].get_window_extent(renderer)), 'Panel titles overlap'
fig.savefig(args.output_dir/'exact_subset_attribution.pdf',bbox_inches='tight');fig.savefig(args.output_dir/'exact_subset_attribution.png',dpi=180,bbox_inches='tight');plt.close(fig)
d=json.loads((args.data_dir/'followup_observations.json').read_text())
def interval(v,signed=False):
 return '['+', '.join(f'{100*float(F(x)):+.2f}' if signed else f'{100*float(F(x)):.2f}' for x in v['fraction'])+']'
tex=r'''\begin{table}[h]\centering\small
\caption{Exploratory generator comparison: 20 tasks, 120 targets, three paired builds and eight input slots. Entries are supported-detection rates with finite-panel identification bounds; differences are feedback minus no-new-feedback. All arms have zero confirmed beyond-suite detections; their complementation bounds are in Appendix~\ref{app:generators}.}
\label{tab:generator-main}
\begin{tabular}{lrrr}\toprule
Generator & Feedback (\%) & No new feedback (\%) & Difference (pp)\\\midrule
'''
for m in ['grok','terra','sol']:
 x=d['models'][m];tex+=m.title()+' & '+interval(x['expected_metrics']['feedback']['detection'])+' & '+interval(x['expected_metrics']['no_feedback']['detection'])+' & '+interval(x['expected_delta'],True)+r'\\'+'\n'
tex+=r'''\bottomrule\end{tabular}
\par\smallskip\begin{minipage}{\linewidth}\footnotesize Terra/Sol share the paired protocol; Grok is an archived comparison with different serving semantics. Historical Luna construction differs and is reported separately.\end{minipage}
\end{table}
'''
(args.output_dir/'followup_main.tex').write_text(tex)
print(json.dumps({'status':'PASS_P0_MATERIALS','mean':float(mean),'tail_probability_K_at_least_5':float(tail),'models':3,'all_inputs_frozen':True,'tail_annotation_outside_axes':True,'count_header_clear':True,'panel_titles_clear':True,'new_model_calls':0,'new_candidate_executions':0}))
