---
id: e6f8f1a411a48285a862810ef73a8b97
제목: LightGBM 하이퍼파라미터 튜닝
아이콘: /notion/icons/gear_gray.svg
상위_페이지_id: 43e8f1a411a4800b85bafde3d2f2d707
순서: 350
형식: html
---

<div class="n-callout" style="background:rgba(120,120,120,.12);"><div class="n-cb"><p><span style="background:rgba(120,120,120,.12);"><b>Run Name</b></span><b> </b><b><code>LightGBM_{target}</code></b></p>
<p><span style="background:rgba(212,76,71,.13);"><b>목적</b></span> 균형</p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 80</li>
<li><code>learning_rate</code>: 0.01~0.1(log)</li>
<li><code>n_estimators</code>: 500~3000</li>
<li><code>num_leaves</code>: 8~64</li>
<li><code>max_depth</code>: 3~8</li>
<li><code>min_child_sample</code>: 20~200</li>
<li><code>subsample</code>: 0.6~0.05</li>
<li><code>colsample_bytree</code>: 0.6~0.95</li>
<li><code>reg_alpha</code>: 1e-3~10.0(log)</li>
<li><code>reg_lambda</code>: 1e-3~10.0(log)</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>RMSLE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>0.509156</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>0.190264</td></tr><tr><td><b><code>general_rt_cnt</code></b></td><td>0.484936</td></tr><tr><td><b><code>sprout_rt_cnt</code></b></td><td>0.193034</td></tr></tbody></table></div>
<hr/>
<p><span style="background:rgba(120,120,120,.12);"><b>Run Name</b></span><b> </b><b><code>LightGBM_{target}_2</code></b></p>
<p><span style="background:rgba(212,76,71,.13);"><b>목적</b></span> 과적합</p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 80</li>
<li><code>learning_rate</code>: 0.005~0.05(log)</li>
<li><code>n_estimators</code>: 1000~5000</li>
<li><code>num_leaves</code>: 4~31</li>
<li><code>max_depth</code>: 3~6</li>
<li><code>min_child_sample</code>: 50~300</li>
<li><code>subsample</code>: 0.5~0.8</li>
<li><code>colsample_bytree</code>: 0.5~0.8</li>
<li><code>reg_alpha</code>: 0.1~50(log)</li>
<li><code>reg_lambda</code>: 0.1~50(log)</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>RMSLE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>0.507784</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>0.190158</td></tr><tr><td><b><code>general_rt_cnt</code></b></td><td>0.483785</td></tr><tr><td><b><code>sprout_rt_cnt</code></b></td><td>0.193148</td></tr></tbody></table></div>
<hr/>
<p><span style="background:rgba(120,120,120,.12);"><b>Run Name</b></span><b> </b><b><code>LightGBM_{target}_3</code></b></p>
<p><span style="background:rgba(212,76,71,.13);"><b>목적</b></span> 과소적합</p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 50</li>
<li><code>learning_rate</code>: 0.02~0.15(log)</li>
<li><code>n_estimators</code>: 300~2500</li>
<li><code>num_leaves</code>: 16~128</li>
<li><code>max_depth</code>: 4~12</li>
<li><code>min_child_sample</code>: 10~150</li>
<li><code>subsample</code>: 0.7~1.0</li>
<li><code>colsample_bytree</code>: 0.7~1.0</li>
<li><code>reg_alpha</code>: 1e-4~5.0(log)</li>
<li><code>reg_lambda</code>: 1e-4~5.0(log)</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>RMSLE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>0.509134</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>0.190315</td></tr><tr><td><b><code>general_rt_cnt</code></b></td><td>0.483761</td></tr><tr><td><b><code>sprout_rt_cnt</code></b></td><td>0.193178</td></tr></tbody></table></div>
<hr/>
<p><span style="background:rgba(120,120,120,.12);"><b>Run Name</b></span><b> </b><b><code>LightGBM_{target}_4</code></b></p>
<p><span style="background:rgba(212,76,71,.13);"><b>목적</b></span> 빠른 실험</p>
<ul>
<li><b>탐색 횟수</b>(<code>n_trials</code>): 40</li>
<li><code>learning_rate</code>: 0.03~0.08(log)</li>
<li><code>n_estimators</code>: 300~1200</li>
<li><code>num_leaves</code>: 15~50</li>
<li><code>max_depth</code>: 4~7</li>
<li><code>min_child_sample</code>: 30~100</li>
<li><code>subsample</code>: 0.7~9.0</li>
<li><code>colsample_bytree</code>: 0.7~9.0</li>
<li><code>reg_alpha</code>: 0.01~5.0(log)</li>
<li><code>reg_lambda</code>: 0.01~5.0(log)</li>
</ul>
<div class="n-tw"><table class="n-table"><tbody><tr><td><b>타깃 (Target)</b></td><td><b>RMSLE</b></td></tr><tr><td><b><code>general_rent_cnt</code></b></td><td>0.511439</td></tr><tr><td><b><code>sprout_rent_cnt</code></b></td><td>0.190656</td></tr><tr><td><b><code>general_rt_cnt</code></b></td><td>0.488227</td></tr><tr><td><b><code>sprout_rt_cnt</code></b></td><td>0.193121</td></tr></tbody></table></div></div></div>
