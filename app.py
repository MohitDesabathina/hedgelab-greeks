from controls import controls
from engine import estimate,simulate,summary,names,pd,np
import streamlit as st

st.set_page_config(page_title="HedgeLab",layout="wide")
st.caption("HEDGELAB   /   16     •     SHORT CALL REPLICATION")
st.title("The cost of hedging")
st.write("Compare five hedge policies on the same 2,000 paths over 63 trading days.")
args,_=controls(dict(seed=("Seed",0,99999,16,1),fee=("Trading cost (bp)",0,50,5,1),every=("Rebalance every N days",1,21,3,1),
    process=("Model · 1 GBM, 2 Heston, 3 jumps",1,3,1,1)))
model=['GBM','Heston','Jumps'][args.pop('process')-1]
from comparison import paired
key=(model,tuple(args.items()))
if st.session_state.get("run_key")!=key:
    st.session_state.run_data=(simulate(**args,model=model),estimate(args["seed"]))
    st.session_state.run_key=key
data,reference=st.session_state.run_data
table=summary(data)
for c,k in zip(st.columns(3),['Delta','Band','All three']):
    c.metric(k+' · error SD',f"{table.loc[k,'Error SD']:.3f}")
st.subheader(model+" · Terminal error")
dist=pd.DataFrame(np.percentile(data['Net'][[0,1,4]],np.arange(1,100),axis=1),
    columns=['Delta','Band','All three'],index=np.arange(1,100))
st.line_chart(dist,x_label='Percentile',y_label='Net P&L per call',height=245)
st.dataframe(table)
st.caption("Guard events count capped or unavailable option ratios. Costs include entry and liquidation.")
st.download_button("Download policy comparison",table.to_csv(),"policies.csv")
st.subheader("Paired error reduction")
baseline=st.selectbox("Reference policy",names)
comparison=paired(data["Net"],names,baseline)
st.caption("Positive reduction means smaller absolute net P&L per call after costs. Shares range from 0 to 1. Pointwise 95% intervals measure simulation noise only. An interval crossing zero leaves the direction uncertain.")
st.dataframe(comparison.round(5))
st.download_button("Download paired estimates",comparison.assign(Reference=baseline,Model=model,**args).to_csv(),"paired.csv")
st.subheader("What drove P&L?")
policy=st.selectbox("Policy",names)
pathwise=pd.DataFrame({k:v[names.index(policy)] for k,v in data.items()})
st.dataframe(pathwise.mean().to_frame("Mean per path").T)
st.download_button("Download path attribution",pathwise.to_csv(),"paths.csv")
st.subheader("GBM reference · 100,000 draws")
st.write("Standard errors (SE) quantify simulation uncertainty. Gamma uses one day of conditional smoothing. Vega is per unit of volatility.")
st.dataframe(reference)
