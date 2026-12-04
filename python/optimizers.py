"""Drop-in optimizers: minimize objective(theta); count EVERY fitness call."""
import numpy as np

def _initialize(objective,lower,upper,initial,opts):
    lo=np.asarray(lower); hi=np.asarray(upper); initial=np.asarray(initial)
    N=opts['population']; budget=opts['max_evals']; rng=np.random.default_rng(opts['seed'])
    if N<2 or budget<N or not np.all(hi>lo): raise ValueError('Invalid search configuration')
    pop=lo+rng.random((N,len(lo)))*(hi-lo); pop[0]=np.clip(initial,lo,hi)
    values=np.array([objective(x.copy()) for x in pop])
    if not np.isfinite(values).all(): raise ValueError('Nonfinite objective')
    i=values.argmin(); best=float(values[i]); xbest=pop[i].copy()
    history=np.minimum.accumulate(values).tolist()
    return rng,pop,values,best,xbest,history

def _result(best,xbest,history):
    return dict(best_position=xbest,best_cost=best,history=np.asarray(history),evals=len(history))

def _stalled(marks,opts):
    """marks: best cost after initialization and after each full iteration. 0 disables."""
    w=opts.get('stall_iters',0)
    return w>0 and len(marks)>w and marks[-w-1]-marks[-1]<opts.get('stall_tol',1e-5)

def optimizer_ga(objective,lower,upper,initial,opts):
    rng,pop,costs,best,xbest,history=_initialize(objective,lower,upper,initial,opts)
    N,D=pop.shape; budget=opts['max_evals']; span=upper-lower; marks=[best]
    while len(history)<budget and not _stalled(marks,opts):
        nxt=pop.copy(); ncost=costs.copy(); nxt[0]=xbest; ncost[0]=best
        for i in range(1,N):
            if len(history)>=budget: break
            a=rng.integers(N,size=2); b=rng.integers(N,size=2)
            p1=pop[a[costs[a].argmin()]];p2=pop[b[costs[b].argmin()]]
            alpha=rng.random(D); child=alpha*p1+(1-alpha)*p2
            mask=rng.random(D)<max(1/D,.05);step=.1*(1-.8*len(history)/budget)
            child=np.clip(child+mask*rng.normal(size=D)*span*step,lower,upper)
            value=float(objective(child.copy()))
            if not np.isfinite(value): raise ValueError('Nonfinite GA objective')
            nxt[i]=child;ncost[i]=value
            if value<best: best=value;xbest=child.copy()
            history.append(best)
        pop,costs=nxt,ncost;marks.append(best)
    return _result(best,xbest,history)

def optimizer_pso(objective,lower,upper,initial,opts):
    rng,pop,costs,best,xbest,history=_initialize(objective,lower,upper,initial,opts)
    N,D=pop.shape; budget=opts['max_evals']; span=upper-lower
    pbest=pop.copy(); velocity=np.zeros_like(pop); marks=[best]
    while len(history)<budget and not _stalled(marks,opts):
        for i in range(N):
            if len(history)>=budget: break
            velocity[i]=.7*velocity[i]+1.5*rng.random(D)*(pbest[i]-pop[i])+1.5*rng.random(D)*(xbest-pop[i])
            velocity[i]=np.clip(velocity[i],-.2*span,.2*span)
            proposal=pop[i]+velocity[i]; hit=(proposal<lower)|(proposal>upper)
            pop[i]=np.clip(proposal,lower,upper);velocity[i,hit]=0
            value=float(objective(pop[i].copy()))
            if not np.isfinite(value): raise ValueError('Nonfinite PSO objective')
            if value<costs[i]:costs[i]=value;pbest[i]=pop[i].copy()
            if value<best:best=value;xbest=pop[i].copy()
            history.append(best)
        marks.append(best)
    return _result(best,xbest,history)

# BPBO: Birds of Prey-Based Optimization (Ghasemi et al., 2025)
def _bpbo_move(rng,x,prey,mean,worst,lower,upper,pi):
    """One BPBO proposal for bird x (before clipping), following the authors' BPBO.m.

    Hunt with probability pi: individual 1/2, cooperative 1/4, competition 1/4
    (nested `rand<rand` tests). Otherwise relocate.
    """
    D=x.size
    if rng.random()<pi:
        if rng.random()<rng.random():                                    # individual hunting
            K=rng.integers(1,3); return x+rng.random(D)*(prey-K*x)
        if rng.random()<rng.random():                                    # cooperative (group) hunting
            K=rng.integers(1,3); return mean+rng.random(D)*(prey-K*mean)
        K=rng.integers(1,3); return x+rng.random(D)*(x-K*worst)          # competition
    return x+rng.random()*(lower+rng.random(D)*(upper-lower))            # relocation

def optimizer_bpbo(objective,lower,upper,initial,opts):
    """Birds of Prey-Based Optimization (Ghasemi et al., 2025), minimization.

    Python port of the authors' MATLAB File Exchange code (v1.0.0). As there:
    mean and "worst" bird (the last slot) are taken at the start of an iteration,
    the prey updates immediately, a bird moves only if it improves, and the
    population is sorted by cost after each iteration. So in the first, unsorted
    iteration the last slot is not necessarily the worst bird.
    """
    rng,pop,costs,best,xbest,history=_initialize(objective,lower,upper,initial,opts)
    N=len(pop); budget=opts['max_evals']; pi=opts.get('pi',.7); marks=[best]
    while len(history)<budget and not _stalled(marks,opts):
        mean=pop.mean(0); worst=pop[-1].copy()
        for i in range(N):
            if len(history)>=budget: break
            proposal=_bpbo_move(rng,pop[i],xbest,mean,worst,lower,upper,pi)
            proposal=np.clip(proposal,lower,upper)
            value=float(objective(proposal.copy()))
            if not np.isfinite(value): raise ValueError('Nonfinite BPBO objective')
            if value<costs[i]: pop[i]=proposal; costs[i]=value
            if value<best: best=value; xbest=proposal.copy()
            history.append(best)
        order=np.argsort(costs,kind='stable'); pop=pop[order]; costs=costs[order]
        marks.append(best)
    return _result(best,xbest,history)

def optimizer_xx_template(objective,lower,upper,initial,opts):
    """Return best_position, best_cost, history (per evaluation), evals.

    opts keys: population, max_evals, seed. Optimize only the passed objective.
    This intentionally raises until the student implements their own heuristic.
    """
    raise NotImplementedError('Implement your selected heuristic here')
