import streamlit as st, numpy as np, matplotlib.pyplot as plt
from PIL import Image
from agrifusion_inference import AgriFusionPredictor

st.set_page_config(page_title="AgriFusion Sentinel", page_icon="🌾")
st.title("🌾 AgriFusion Sentinel")
st.caption("Research prototype — not a substitute for an agronomist's diagnosis.")

@st.cache_resource
def load():
    return AgriFusionPredictor(".")
pred = load()
f = st.file_uploader("Upload a leaf / plant image", type=["jpg", "jpeg", "png", "webp", "bmp"])
if f:
    img = Image.open(f)
    out = pred.predict(img, topk=3, with_cam=True)
    c1, c2 = st.columns(2)
    c1.image(img, caption="Input", use_container_width=True)
    fig, ax = plt.subplots(); ax.imshow(out["input_image"]); ax.imshow(out["gradcam"], cmap="jet", alpha=0.4); ax.axis("off")
    c2.pyplot(fig); c2.caption("Grad-CAM: regions that influenced the score (not proof of cause)")
    top = out["disease_topk"][0]
    (st.warning if out["low_confidence"] else st.success)(f"{top['class']} — calibrated confidence {top['prob']:.1%}")
    st.table([{"class": d["class"], "probability": f"{d['prob']:.1%}"} for d in out["disease_topk"]])
    if "crop" in out:
        st.write(f"Crop (auxiliary head): **{out['crop']['class']}** ({out['crop']['prob']:.1%})")
    st.caption(f"Predictive entropy {out['entropy']:.3f} · temperature {out['temperature']:.2f}")
