"""Data-only manuscript figures; never executes candidate programs or calls models."""
from pathlib import Path
from fractions import Fraction
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from figure_style import apply_style
P=Path(__file__).resolve().parent
D=P/'data'; G=P/'generated'; G.mkdir(exist_ok=True)
apply_style()
plt.rcParams['savefig.bbox']='tight'
blue='#235C82';gold='#B87524';gray='#707070';green='#407660'
def read(n):return json.loads((D/n).read_text())
def save(fig,name):
 fig.savefig(G/(name+'.pdf'));fig.savefig(G/(name+'.png'),dpi=180);plt.close(fig)
r=read('build_selection_result.json')['C@32'];a=read('build_selection_acceptance_ablation.json')['32']
fig,ax=plt.subplots(1,2,figsize=(7.1,2.65),gridspec_kw={'width_ratios':[1.35,1]})
names=['Uniform','Accepted only','Joint selector','Target oracle'];vals=np.array([r['uniform'],a['accepted_only'],r['selected'],r['oracle']])*100
ax[0].barh(np.arange(4),vals,color=[gray,green,blue,'#B7B7B7'],height=.62);ax[0].invert_yaxis();ax[0].set_yticks(range(4),names);ax[0].set_xlim(0,27);ax[0].set_xlabel('Original mismatch score, New@32 (%)')
for i,v in enumerate(vals):ax[0].text(v+.3,i,f'{v:.2f}',va='center',fontsize=9)
ax[0].set_title('(a) Selection from three builds',loc='left')
components=[a['acceptance_effect']['mean']*100,a['coverage_increment_effect']['mean']*100,r['tie_loss']*100];labs=['Build\nacceptance','Added\ncoverage','Unresolved\nties'];cs=[green,blue,'#B7B7B7']
ax[1].bar(range(3),components,color=cs,width=.65);ax[1].set_xticks(range(3),labs,fontsize=9);ax[1].set_ylim(0,1.6);ax[1].set_ylabel('Target-oracle headroom (pp)');ax[1].set_title('(b) Where the 1.95 pp goes',loc='left')
for i,v in enumerate(components):ax[1].text(i,v+.04,f'{v:.2f}',ha='center')
ax[1].text(.98,.98,'Values rounded',transform=ax[1].transAxes,ha='right',va='top',fontsize=8,color=gray)
fig.tight_layout(w_pad=2);save(fig,'selection')
r=read('prospective_panel_result.json');s=read('prospective_panel_omission_sensitivity.json');omit=next(x for x in s['leave_one_task_out'] if x['omitted_task']=='HumanEval/124')
fig,axs=plt.subplots(1,2,figsize=(7.1,2.95),gridspec_kw={'width_ratios':[1,1.35]})
for ax,rows,xlabel,title in [(axs[0],[('Joint C32',r['metrics']['complement_joint']['macro']),('Uniform C32',r['metrics']['complement_uniform']['macro']),('Accepted only',r['metrics']['complement_accepted_only']['macro']),('Boundary32',r['metrics']['complement_boundary']['macro']),('SuiteGreedy32',r['metrics']['complement_suite_greedy']['macro'])],'Beyond-suite support (%)','(a) Primary endpoint: 120 targets'),(axs[1],[('All 20 tasks',r['metrics']['detection_joint_minus_boundary']['macro']),('Without HE124',[float(Fraction(x)) for x in omit['bounds']['detection_joint_minus_boundary']]),('Joint - uniform',r['metrics']['detection_joint_minus_uniform']['macro'])],'Supported detection difference (pp)','(b) Secondary endpoint and sensitivity')]:
 for i,(label,b) in enumerate(rows):
  l,u=np.array(b)*100;ax.plot([l,u],[i,i],lw=3,color=blue);ax.scatter([l,u],[i,i],s=27,color=blue,zorder=3)
  ax.text(u+.10,i,f'[{l:.2f}, {u:.2f}]',va='center',fontsize=8)
 ax.set_yticks(range(len(rows)),[x[0] for x in rows],fontsize=9);ax.invert_yaxis();ax.set_ylim(len(rows)-.5,-.65);ax.axvline(0,color='#BBBBBB',lw=1,zorder=0);ax.set_xlabel(xlabel);ax.set_title(title,loc='left',fontsize=10)
axs[0].set_title('(a) Primary: 120 targets',loc='left',fontsize=10,pad=26)
axs[1].set_title('(b) Secondary detection',loc='left',fontsize=10,pad=26)
axs[0].text(0,1.04,'Identification bounds (not CIs)',transform=axs[0].transAxes,fontsize=8,va='bottom')
axs[1].text(0,1.04,'First two rows: Joint C32 − Boundary32',transform=axs[1].transAxes,fontsize=8,va='bottom')
axs[0].set_xlim(-.15,4.3);axs[1].set_xlim(-.9,5.7);fig.tight_layout(w_pad=1.8);save(fig,'confirmation')
dev=read('compression_independent.json');new=read('codellama_retention_result.json');methods=['C','B+random','B+greedy']
fig,axs=plt.subplots(1,2,figsize=(7.1,2.75))
for ax,title,macro,micro,labels in [(axs[0],'(a) Development: 18 targets / 7 tasks',[dev['methods'][m]['U_macro'] for m in methods],[dev['methods'][m]['U_micro'] for m in methods],['C8','Random8','Greedy8']),(axs[1],'(b) CodeLlama: 6 targets / 4 tasks',[new['metrics'][m]['macro_interval'][0] for m in methods],[new['metrics'][m]['micro_interval'][0] for m in methods],['C8','Random8','Greedy8'])]:
 x=np.arange(3);ax.bar(x-.17,np.array(macro)*100,.33,color=blue,label='Task macro');ax.bar(x+.17,np.array(micro)*100,.33,color=gold,label='Target micro');ax.axhline(95,ls='--',lw=1,color=gray);ax.set_xticks(x,labels);ax.set_ylim(0,112);ax.set_title(title,loc='left',fontsize=10);ax.set_ylabel('Complete-suite retention (%)')
 for xx,v in zip(x-.17,macro):ax.text(xx,v*100+2,f'{v*100:.1f}',ha='center',fontsize=8)
 for xx,v in zip(x+.17,micro):ax.text(xx,v*100+2,f'{v*100:.1f}',ha='center',fontsize=8)
axs[0].legend(ncol=2,loc='upper left',bbox_to_anchor=(0,1.02),frameon=False,fontsize=8);axs[1].text(2.45,98,'95% criterion',ha='right',fontsize=8,color='#555555')
fig.tight_layout(w_pad=2);save(fig,'compression')
print('Wrote three vector figures from frozen exports.')
