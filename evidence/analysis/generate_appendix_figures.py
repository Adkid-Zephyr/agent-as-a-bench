"""Plot the appendix figures from the recorded deployment outcomes."""
from pathlib import Path
import json
from figure_style import apply_style
HERE=Path(__file__).resolve().parent
DATA=HERE/'data'
OUT=HERE/'generated'
def task_num(t): return int(t.rsplit('/',1)[1])
METHODS = ['M+', 'A', 'B', 'C', 'D', 'R']
SMALL = ['M+', 'C', 'D', 'B+random', 'B+greedy']
PALETTE = {'M+':'#C8873E', 'A':'#C65D57', 'B':'#8B78AF', 'C':'#277F8E',
           'D':'#5877A5', 'R':'#8E969D', 'B+random':'#7E8991',
           'B+greedy':'#4B5965', 'Full B+':'#24313A'}
LABEL = {**{m:m for m in METHODS}, 'B+random':'B+ random',
         'B+greedy':'B+ greedy', 'Full B+':'Full B+'}
STATUSES = ['PASS', 'REPRESENTATION_ONLY', 'UNICODE_POLICY_UNKNOWN',
            'TARGET_INVALID', 'UNKNOWN', 'SPEC_SUPPORTED_ERROR']
STATUS_COLORS = ['#D9DFE3', '#8B78AF', '#AEB4B8', '#CDBBA5', '#747C82', '#277F8E']
INK = '#24313A'

def style():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.labelsize':8,
                         'axes.titlesize':9,'xtick.labelsize':8,'ytick.labelsize':8,
                         'legend.fontsize':8,'pdf.fonttype':42,'svg.fonttype':'none',
                         'axes.spines.top':False,'axes.spines.right':False,
                         'axes.linewidth':.55,'xtick.major.width':.55,'ytick.major.width':.55,
                         'text.color':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,
                         'savefig.facecolor':'white'})
    apply_style(body_size=8.5,title_size=9)
    return plt


def savefig(fig,name):
    for ext in ['pdf','svg','png']:
        fig.savefig(OUT/(name+'.'+ext),dpi=240)
    import matplotlib.pyplot as plt
    plt.close(fig)


def residual_plot(d):
    plt=style()
    from matplotlib.patches import Rectangle, Patch
    from matplotlib.colors import to_rgba
    fig=plt.figure(figsize=(5.5,5.6))
    fig.text(.075,.976,'(a) Every selected candidate, by configuration',weight='bold',fontsize=9,va='top')
    fig.text(.075,.938,'One column = one target; any of 3 runs, up to 32 slots',fontsize=8.5)
    ax=fig.add_axes([.075,.664,.615,.215])
    matrix=d['candidate_matrix']
    xpos=lambda i:i+(2 if i>=63 else 0)+(2 if i>=64 else 0)
    for i,row in enumerate(matrix):
        for y,m in enumerate(METHODS):
            x=xpos(i)
            if row[m]:
                unknown=row['full_Bplus_status']=='PASS' and not row['spec_supported']
                ax.add_patch(Rectangle((x-.46,y-.38),.92,.76,
                                      facecolor='#E8EAEB' if unknown else PALETTE[m],
                                      edgecolor='#626D76' if unknown else 'none',lw=.35,
                                      hatch='///' if unknown else None))
            else:
                ax.add_patch(Rectangle((x-.46,y-.38),.92,.76,facecolor='#F4F5F6',edgecolor='none'))
    ax.set_xlim(-.7,85.2);ax.set_ylim(5.6,-.65)
    ax.set_yticks(range(6),METHODS);ax.tick_params(axis='y',length=0,pad=4)
    for tick,m in zip(ax.get_yticklabels(),METHODS):tick.set_color(PALETTE[m]);tick.set_weight('bold')
    ax.set_xticks([])
    for s in ax.spines.values():s.set_visible(False)
    for lo,hi,lab in [(0,62,'63 overlap'),(65,65,'1†'),(68,84,'17')]:
        ax.plot([lo-.4,hi+.4],[-.62,-.62],color='#65717B',lw=.7,clip_on=False)
        ax.text((lo+hi)/2,-.98,lab,ha='center',va='bottom',fontsize=8.5)
    counts=fig.add_axes([.73,.664,.25,.215]);counts.set_xlim(-.5,2.5);counts.set_ylim(5.6,-.65);counts.axis('off')
    for j,lab in enumerate(['B+\nreject','Spec.\nerror','Uncon-\nfirmed']):
        counts.text(j,-.88,lab,ha='center',va='bottom',fontsize=8.5)
    for y,r in enumerate(d['candidate_methods']):
        for j,k in enumerate(['fullBplus_overlap','spec_supported','no_supported_witness']):
            counts.text(j,y,str(r[k]),ha='center',va='center',weight='bold' if j==1 and r[k] else 'normal',fontsize=8.5)
    fig.text(.075,.635,'Rows overlap; hatched targets remain unconfirmed.',fontsize=8.5)
    fig.text(.075,.599,'(b) Exhaustive semantic observation on all 18 survivors',weight='bold',fontsize=9)
    fig.text(.075,.566,'8,694 target slots; 1,711 recovered suffix slots',fontsize=8.5)
    ax=fig.add_axes([.245,.155,.732,.333])
    taskrows=d['survivor_tasks']
    for i,r in enumerate(taskrows):
        for j,s in enumerate(STATUSES):
            n=r[s]
            alpha=.10+.80*n/r['slots'] if n else .035
            rgb=to_rgba(STATUS_COLORS[j],alpha)
            hatch='///' if n and s in ['UNICODE_POLICY_UNKNOWN','UNKNOWN'] else None
            ax.add_patch(Rectangle((j-.48,i-.46),.96,.92,facecolor=rgb,edgecolor='#9AA4AD' if hatch else '#CAD0D4',lw=.35,hatch=hatch))
            ax.text(j,i,f'{n:,}',ha='center',va='center',fontsize=8.5,
                    weight='bold' if n and s!='PASS' else 'normal')
    ax.set_xlim(-.5,5.5);ax.set_ylim(8.5,-.5)
    ax.set_yticks(range(9),[f"{task_num(r['task_id'])}  ({r['targets']}; {r['slots']:,})" for r in taskrows])
    ax.set_xticks(range(6),['Value\ncompatible','Repr.\nonly','Unicode\nunknown','Invalid\ninput','Runtime\nunknown','Spec.\nerror'])
    ax.xaxis.tick_top();ax.tick_params(length=0,pad=5)
    for s in ax.spines.values():s.set_visible(False)
    fig.text(.075,.530,'HE task\n(targets; slots)',fontsize=8.5,va='top')
    fig.text(.075,.117,'Total',fontsize=8.5,weight='bold')
    for j,s in enumerate(STATUSES):
        fig.text(.245+.732*(j+.5)/6,.117,f'{sum(r[s] for r in taskrows):,}',ha='center',fontsize=8.5,weight='bold')
    fig.text(.075,.062,'† HE12: C first at run 0 / slot 11; D at run 2 / slot 5.\nSix supported slots share one target and the input [""].',fontsize=8.5,linespacing=1.45)
    savefig(fig,'deployment_residual')


def compression_plot(d):
    plt=style()
    from matplotlib.patches import Rectangle
    from matplotlib.colors import to_rgba
    fig=plt.figure(figsize=(5.5,5.1))
    fig.text(.075,.973,'(a) Retaining complete-suite detections with 8 slots',weight='bold',fontsize=9,va='top')
    fig.text(.075,.931,'Separate panel: 24 tasks / 87 targets; U = 18 targets in 7 tasks',fontsize=8.5)
    ax=fig.add_axes([.205,.566,.54,.269]);methods=SMALL+['Full B+']
    for i,m in enumerate(methods):
        for j,r in enumerate(d['compression_tasks']):
            n,k=r['n_U'],r[m];rate=k/n
            ax.add_patch(Rectangle((j-.47,i-.44),.94,.88,facecolor=to_rgba(PALETTE[m],.75 if rate else .065),edgecolor='none'))
            ax.text(j,i,f'{k}/{n}',ha='center',va='center',fontsize=8.5,
                    color='white' if rate else INK,weight='bold' if rate else 'normal')
    ax.set_xlim(-.5,6.5);ax.set_ylim(5.6,-.5)
    ax.set_yticks(range(6),[LABEL[m] for m in methods]);ax.tick_params(length=0,pad=5)
    ax.set_xticks(range(7),[str(task_num(r['task_id']))+('†' if r['task_id']=='HumanEval/22' else '') for r in d['compression_tasks']])
    ax.xaxis.tick_top()
    for spine in ax.spines.values():spine.set_visible(False)
    agg=fig.add_axes([.788,.566,.20,.269]);agg.set_xlim(-.5,1.5);agg.set_ylim(5.6,-.5);agg.axis('off')
    for j,s in enumerate(['Task\nmacro','Target\nmicro']):agg.text(j,-.68,s,va='bottom',ha='center',fontsize=8.5)
    for i,r in enumerate(d['compression_metrics']):
        agg.text(0,i,f"{100*r['macro']:.1f}",ha='center',va='center',fontsize=8.5)
        agg.text(1,i,f"{100*r['micro']:.1f}",ha='center',va='center',fontsize=8.5)
    fig.text(.075,.525,'Cells: detected / U targets. Aggregate retention in %.',fontsize=8.5)
    fig.text(.075,.490,'† HE22 depends on the frozen bool/int oracle policy.',fontsize=8.5)
    fig.text(.075,.441,'(b) C minus each comparator, with task-cluster uncertainty',weight='bold',fontsize=9)
    axes=[fig.add_axes([.205,.19,.325,.205]),fig.add_axes([.655,.19,.325,.205])]
    for ax,metric,title in zip(axes,['macro','micro'],['Task macro difference','Target micro difference']):
        for i,row in enumerate(d['compression_paired']):
            lo,hi=[100*v for v in row[metric+'_ci95']];val=100*row[metric]
            col=PALETTE[row['comparator']]
            ax.plot([lo,hi],[i,i],color=col,lw=1.2)
            ax.plot([lo,lo],[i-.055,i+.055],color=col,lw=.9);ax.plot([hi,hi],[i-.055,i+.055],color=col,lw=.9)
            ax.scatter([val],[i],s=24,marker='o',facecolors=PALETTE['C'],edgecolors='white',lw=.35,zorder=4)
        ax.axvline(0,color='#818A91',lw=.7,ls='--',zorder=0)
        ax.set_xlim(-100,100);ax.set_xticks([-100,0,100]);ax.set_ylim(3.6,-.6)
        ax.set_yticks(range(4),[LABEL[r['comparator']] for r in d['compression_paired']] if metric=='macro' else [])
        ax.tick_params(axis='y',length=0,pad=4);ax.set_xlabel('Percentage points')
        ax.set_title(title,fontsize=8.5,pad=7,fontweight='normal')
        ax.spines['left'].set_visible(False);ax.grid(axis='x',color='#E7EAEC',lw=.5,zorder=0)
    fig.text(.075,.040,'95% exact empirical bootstrap intervals; 7 tasks resampled jointly.\nEqual macro means do not establish equivalence or 95% retention.',fontsize=8.5,linespacing=1.35)
    savefig(fig,'deployment_compression')


def cost_plot(d):
    plt=style()
    import numpy as np
    from matplotlib.patches import Patch
    fig=plt.figure(figsize=(5.5,5.65))
    fig.text(.075,.973,'(a) Application wall time for every evaluation target',weight='bold',fontsize=9,va='top')
    fig.text(.075,.924,'All 87 targets; crosses: 7 full-B+ UNKNOWNs',fontsize=8.5)
    fig.text(.075,.895,'Black lines: median across all 87 targets',fontsize=8.5)
    ax=fig.add_axes([.145,.528,.83,.330]);methods=SMALL+['Full B+']
    rows=d['target_wall'];ids=[]
    for r in rows:
        if r['target_id'] not in ids:ids.append(r['target_id'])
    unknown_ids=[t for t in ids if next(r for r in rows if r['target_id']==t)['full_Bplus_status']=='UNKNOWN']
    jitter={tid:(i%11-5)*.033 for i,tid in enumerate(ids)}
    for x,m in enumerate(methods):
        mr=[r for r in rows if r['method']==m]
        known=[r for r in mr if r['full_Bplus_status']!='UNKNOWN']
        ukn=[r for r in mr if r['full_Bplus_status']=='UNKNOWN']
        ax.scatter([x+jitter[r['target_id']] for r in known],[r['wall_seconds'] for r in known],
                   s=12,facecolors=PALETTE[m],edgecolors='white',linewidths=.25,alpha=.65,zorder=3)
        ax.scatter([x+jitter[r['target_id']] for r in ukn],[r['wall_seconds'] for r in ukn],
                   s=26,marker='x',color='#59636C',linewidths=.9,zorder=4)
        med=np.median([r['wall_seconds'] for r in mr]);ax.plot([x-.25,x+.25],[med,med],color=INK,lw=1.1,zorder=5)
    ax.set_yscale('log');ax.set_ylim(.15,120);ax.set_yticks([.2,1,10,100],['0.2','1','10','100'])
    ax.set_xlim(-.55,5.55);ax.set_xticks(range(6),['M+','C','D','B+\nrandom','B+\ngreedy','Full B+'])
    ax.set_ylabel('Wall seconds / target (log scale)');ax.grid(axis='y',color='#E4E8EB',lw=.5)
    fig.text(.075,.451,'(b) Application-time totals',weight='bold',fontsize=9)
    ax=fig.add_axes([.21,.230,.56,.18])
    for y,row in enumerate(d['compression_metrics']):
        col=PALETTE[row['method']];normal=row['wall_80'];unk=row['wall_unknown7']
        ax.barh(y,normal,color=col,height=.60,lw=0)
        ax.barh(y,unk,left=normal,color='#E1E4E6',hatch='///',edgecolor='#6F7981',linewidth=.3,height=.60)
        ax.text(normal+unk+3,y,f'{normal+unk:.1f}',va='center',fontsize=8.5)
    ax.set_yticks(range(6),[LABEL[m] for m in methods]);ax.invert_yaxis();ax.set_xlim(0,375)
    ax.set_xticks([0,100,200,300]);ax.set_xlabel('Total wall seconds: all 87 targets');ax.tick_params(axis='y',length=0)
    ax.grid(axis='x',color='#E4E8EB',lw=.5);ax.set_axisbelow(True)
    ax.spines['left'].set_visible(False)
    side=fig.add_axes([.83,.230,.15,.18]);side.set_ylim(5.5,-.5);side.axis('off')
    side.text(.5,-.8,'Resolved 80\nwall seconds',ha='center',va='bottom',fontsize=8.5)
    for y,r in enumerate(d['compression_metrics']):side.text(.5,y,f"{r['wall_80']:.2f}",ha='center',va='center',fontsize=8.5)
    fig.legend(handles=[Patch(facecolor='#8E969D',label='Solid: 80 full-B+ resolved targets'),
                        Patch(facecolor='#E1E4E6',edgecolor='#6F7981',hatch='///',label='Hatched: 7 full-B+ UNKNOWN targets')],
               loc='lower left',bbox_to_anchor=(.067,.082),frameon=False,ncol=1,handlelength=1.5,labelspacing=.4)
    fig.text(.075,.026,'One observed application per target; bars include sandbox overhead.\nFull B+ uses two groups; historical construction wall time is unknown.',fontsize=8.5,linespacing=1.3)
    savefig(fig,'deployment_cost')


if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    d=json.loads((DATA/'deployment_derived.json').read_text())
    assert len(d['candidate_matrix'])==81
    assert len(d['target_wall'])==87*6
    assert sum(r['slots'] for r in d['survivor_tasks'])==8694
    residual_plot(d);compression_plot(d);cost_plot(d)
    print('PASS: 3 appendix figures redrawn from unchanged frozen projection.')
