"""Train a small causal attention model. Run with Python 3 and NumPy."""
import numpy as np
import json
rng = np.random.default_rng(42)
leads = [2, 4, 8, 16]
steps = [400, 800, 1600, 3200, 6400, 12800]
cases = [(s,l) for s in steps for l in leads]
train = [(s,l) for s,l in cases if (s,l) not in [(3200,4),(3200,8)]]
outputs = sorted({s//l for s,l in cases})
vocab = ['lead','steps'] + list(map(str,steps+leads))
def inputs(rows):
    return np.array([[vocab.index(str(t)) for t in (s,'lead',l,'steps')] for s,l in rows])
X = inputs(train)
Y = np.array([outputs.index(s//l) for s,l in train])
d = 16
def rand(n,m):
    return rng.normal(0,n**-.5,(n,m))
E,Q,K,V,H,W = params = [rand(len(vocab),d),rand(d,d),rand(d,d),rand(d,d),rand(d,32),rand(32,len(outputs))]
def soft(x):
    e = np.exp(x-x.max(-1,keepdims=True))
    return e/e.sum(-1,keepdims=True)
def forward(ids):
    # Only the last position predicts a token, so only its query is needed.
    x = E[ids]
    q = x[:,-1]@Q
    k,v = x@K,x@V
    a = soft((k*q[:,None]).sum(-1)/np.sqrt(d))
    z = x[:,-1]+(a[:,:,None]*v).sum(1)
    h = np.tanh(z@H)
    p = soft(h@W)
    return x,q,k,v,a,z,h,p
m = [np.zeros_like(w) for w in params]
u = [np.zeros_like(w) for w in params]
for i in range(1,801):
    x,q,k,v,a,z,h,p = forward(X)
    g = (p-np.eye(len(outputs))[Y])/len(Y)
    dh = (g@W.T)*(1-h*h)
    dz = dh@H.T
    dv = a[:,:,None]*dz[:,None]
    da = (v*dz[:,None]).sum(-1)
    ds = a*(da-(da*a).sum(-1,keepdims=True))/np.sqrt(d)
    dk = ds[:,:,None]*q[:,None]
    dq = (ds[:,:,None]*k).sum(1)
    dx = dk@K.T+dv@V.T
    dx[:,-1] += dz+dq@Q.T
    de = np.zeros_like(E)
    np.add.at(de,X,dx)
    grads = [de,x[:,-1].T@dq,x.reshape(-1,d).T@dk.reshape(-1,d),
             x.reshape(-1,d).T@dv.reshape(-1,d),z.T@dh,h.T@g]
    for j,(w,grad) in enumerate(zip(params,grads)):
        m[j] = .9*m[j]+.1*grad
        u[j] = .999*u[j]+.001*grad**2
        w -= .01*(m[j]/(1-.9**i))/(np.sqrt(u[j]/(1-.999**i))+1e-8)
def trace(rows):
    x,q,k,v,a,z,h,p = forward(inputs(rows))
    return [dict(steps=s,lead=l,expected=s//l,output=outputs[int(row.argmax())],
                 probabilities=dict(zip(outputs,row.tolist())),attention=a[i].tolist(),
                 embedding=x[i].tolist(),residual=z[i].tolist(),hidden=h[i].tolist())
            for i,((s,l),row) in enumerate(zip(rows,p))]
saved = trace([(3200,4),(3200,8)])
print('Training correct',int((forward(X)[-1].argmax(1)==Y).sum()),'of',len(Y))
for r in saved:
    print(r['lead'],r['output'],max(r['probabilities'].values()),r['attention'])
with open('trace.json','w') as f:
    json.dump(saved,f,indent=2)
