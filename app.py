from fastapi import FastAPI
app=FastAPI(title='venus-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'venus-agent'}
