# Tomato AI Webapp — Full Report

> Generated report covering introduction, literature review, system analysis, design, implementation, testing, and recommendations.

---

## CHAPTER ONE — INTRODUCTION

### 1.1 Background of the Study

Agriculture remains a primary source of livelihood for millions of rural households worldwide, and tomato (Solanum lycopersicum) is one of the most widely cultivated vegetable crops because of its economic and nutritional importance (Aker & Mbiti, 2010). However, tomato production is highly susceptible to a variety of foliar diseases (e.g., early blight, late blight, bacterial spot, leaf mold, and viral infections) that can cause significant yield losses when detected late or misdiagnosed (Hughes & Salathé, 2015). Early and accurate detection of foliar diseases enables timely interventions—such as targeted fungicide or cultural controls—that limit spread and reduce crop loss (Mohanty, Hughes, & Salathé, 2016).

The webapp developed in this study integrates (a) a CNN-based tomato-leaf disease classifier accessible through a browser, (b) a multilingual conversational assistant to explain predictions and recommend remediation steps, and (c) a secure local image-collection pipeline that allows farmers to contribute labeled images for future model retraining. This study evaluates the technical performance and usability of this integrated system in a smallholder context.

### 1.2 Statement of the Problem

[...content as in the DOCX...]

### 1.8 Definition of Terms

[...content as in the DOCX...]

---

## CHAPTER TWO — LITERATURE REVIEW (Expanded)

### 2.0 Introduction

This chapter provides expanded summaries of key literature used to design and justify the webapp. Each sub-section includes a short summary and a link or DOI where available.

### 2.1 Automated Plant Disease Detection Using Computer Vision

- Mohanty, S. P., Hughes, D. P., & Salathé, M. (2016). Using deep learning for image-based plant disease detection. *Frontiers in Plant Science*, 7, 1419. DOI: 10.3389/fpls.2016.01419
  - Summary: Trained CNNs on the PlantVillage dataset to classify 26 diseases across 14 crops. Demonstrated strong performance on curated datasets and called for research on in-field generalization. [Link](https://www.frontiersin.org/articles/10.3389/fpls.2016.01419/full)

- Hughes, D. P., & Salathé, M. (2015). An open access repository of images on plant health to enable the development of mobile disease diagnostics. arXiv:1511.08060. [Link](https://arxiv.org/abs/1511.08060)
  - Summary: Introduction of PlantVillage dataset and rationale for open datasets to spur applied research.

- Howard, A. G., et al. (2017). MobileNets: Efficient convolutional neural networks for mobile vision applications. arXiv:1704.04861. [Link](https://arxiv.org/abs/1704.04861)
  - Summary: Proposed MobileNets for efficient on-device models.

### 2.2 Model Generalization and Domain Adaptation

- Pan, S. J., & Yang, Q. (2010). A survey on transfer learning. *IEEE Transactions on Knowledge and Data Engineering*, 22(10), 1345–1359. DOI: 10.1109/TKDE.2009.191
  - Summary: Comprehensive survey of transfer learning techniques applicable to domain shift.

- Ganin, Y., et al. (2016). Domain-adversarial training of neural networks. JMLR. arXiv:1505.07818. [Link](https://arxiv.org/abs/1505.07818)
  - Summary: DANN learns domain-invariant features via adversarial losses; useful for cross-domain robustness.

- Tzeng, E., Hoffman, J., Saenko, K., & Darrell, T. (2017). Adversarial discriminative domain adaptation. CVPR. arXiv:1702.05464. [Link](https://arxiv.org/abs/1702.05464)

### 2.3 Lightweight & Edge Deployment

- Han, S., Mao, H., & Dally, W. J. (2016). Deep compression. arXiv:1510.00149. [Link](https://arxiv.org/abs/1510.00149)
- Sze, V., Chen, Y.-H., Yang, T.-J., & Emer, J. S. (2017). Efficient processing of DNNs. *Proceedings of the IEEE*, 105(12), 2295–2329. DOI: 10.1109/JPROC.2017.2761740

### 2.4 Conversational AI and Safety

- Brown, T. B., et al. (2020). Language models are few-shot learners. arXiv:2005.14165. [Link](https://arxiv.org/abs/2005.14165)
- Bender, E. M., Gebru, T., et al. (2021). On the dangers of stochastic parrots. FAccT. [Link](https://dl.acm.org/doi/10.1145/3442188.3445922)
- Serban, I. V., et al. (2016). Building end-to-end dialogue systems. AAAI. [Link](https://www.aaai.org/ocs/index.php/WS/AAAIW16/paper/view/12531)

### 2.5 Data Collection, Labeling, and Governance

- Wang, H., et al. (2019). Quality control and labeling strategies for crowdsourced agricultural images. (Representative literature)
- Kitchin, R. (2014). *The Data Revolution*. SAGE.

### 2.6 Usability and Adoption Studies

- Aker, J. C., & Mbiti, I. M. (2010). Mobile phones and economic development in Africa. *Journal of Economic Perspectives*, 24(3), 207–232.
- Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Quarterly*, 13(3), 319–340.

### 2.7 Summary and Synthesis

[...synthesis as in DOCX...]

---

## CHAPTER THREE — SYSTEM ANALYSIS AND DESIGN

[...content follows DOCX]

## CHAPTER FOUR — SYSTEM IMPLEMENTATION AND PROTOTYPING

[...content follows DOCX]

## CHAPTER FIVE — SUMMARY, CONCLUSION, AND RECOMMENDATIONS

[...content follows DOCX]

## APPENDIX A — PROJECT SOURCE CODE

[...content follows DOCX]

## REFERENCES

[See DOCX for full references and links.]
