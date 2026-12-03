# Aseprite 操作与验收（Antigravity）

## 检查源图网格

随包 Python 工具需要 Pillow 与 NumPy。在 macOS/Linux 可使用 `python3`（若当前环境缺少依赖，可用 `uv run --with pillow --with numpy python3` 运行）。诊断图与输出稿分开保存。用同一源图分别测量全图和头部、手持物、平台边缘等有代表性的局部，并在生成叠加图后用 `read_file` 实际查看。坐标为源文件像素，区域的右、下边界不包含在内。

```sh
python3 scripts/grid_probe.py SOURCE.png --pitch-range 8 18 --region 40 50 180 210 --overlay work/region-grid.png
python3 scripts/grid_probe.py SOURCE.png --pitch-range 8 18 --region 40 50 180 210 --overlay work/alternate-grid.png --overlay-grid 14.3 13.5 1.5 0.6
```

保存终端 JSON 或将其写入工作目录。测量用不透明区域的强色差边缘推断周期。周期一致性只是线索，细长直边、二倍周期和局部纹理可能产生高分。通过 `read_file` 对照叠加线和实际色块，比较相邻区域能否共用同一格距与原点；可手动指定另一组格线。若原图没有一致网格，说明依据，并确认目标网格上仍保得住重要轮廓与色阶。细线、眼睛、枪管或开口容易在降采样中增厚、断开或消失，优先做局部对照。

## 制作原生稿

- 若源图是精确的整数放大，按实际对齐的源格无损取样，再按锚点放入目标画布。逻辑画布可以包含留白，主体不必填满。
- 若近似格线能解释关键色块，比较格心、格内代表色或覆盖率采样。确定横纵格距与起点后，每个源格对应一个逻辑像素。对照关键轮廓及局部比例，按需要单独重画误采样的区域。
- 若仅有局部周期而设计已可读，在 Aseprite 中对比最近邻与格内代表色等底稿。保住生成稿的物体结构、体积明暗及需要的渐变或有意抖动。使用适合当前场景的色板，透明度、删杂点和降色都要结合局部检查。
- 可通过 Aseprite 界面或批处理 Lua 建立画布、图层、采样和修整。脚本参数及改动记录存入本次工作目录。优先用新文档或副本保存，隐藏图层或独立文件保留转换底稿。核对隐藏底稿不会进入导出。索引模式下重新打开核对实际 RGBA，避免调色板索引复制错误。

## 分层景物

输入需具备实际独立层或清楚的上游图层依据。仅有合成参考时，先判断被遮挡内容是否已有来源。需补画的独立层交回图像制作。已有整景可以按整景交付。

各层共用逻辑画布和明确的原点，按从后往前组织。若交付裁切图，记录可恢复原坐标的偏移。按项目检查层的覆盖和透明度、近远景对比、平台或开口连续性、前景遮挡和路面锚点。完整复核时打开、关闭各层查看边缘和负形，再用 `read_file` 看合成预览。保存可见交付层和隐藏对照底稿，避免把编辑前后两层误交付成空间层。

## 核验

在 Aseprite 中重新打开保存的源文件，并单独导出 PNG 到工作目录。macOS 下若 `aseprite` 未加入 `PATH`，可直接调用 `/Applications/Aseprite.app/Contents/MacOS/aseprite`：

```sh
ASEPRITE_BIN="${ASEPRITE_BIN:-$(command -v aseprite || echo /Applications/Aseprite.app/Contents/MacOS/aseprite)}"
"$ASEPRITE_BIN" --batch DOCUMENT.aseprite --save-as WORK/reopened.png
```

使用 [verify_pixels.py](../scripts/verify_pixels.py) 验证原生画布、透明度、实际可见 RGB 色数和可见范围。若项目已有等效验证脚本，可沿用。对每个交付层分别应用自身规格，另对合成稿核对叠合、预览和重开导出。命令中的尺寸、色数、倍率和透明度均替换为本次规格。

```sh
python3 scripts/verify_pixels.py native.png --canvas 64 64 --alpha binary --colors 32 --preview preview.png 16 --roundtrip WORK/reopened.png
python3 scripts/verify_pixels.py composite.png --canvas 640 360 --alpha opaque --layer background.png --layer map.png --layer foreground.png --preview preview.png 3 --roundtrip WORK/reopened.png
```

独立层按从后到前传入，示例适用于相同画布、共同左上角和普通透明叠合。带偏移或特殊混合模式时先按声明的坐标与混合规则重建核验。工具以解码后的 RGBA 比较图像，完全透明像素下的 RGB 不参与比较。成功返回 0，发现技术不一致返回 2。技术核验外，仍需通过 `read_file` 完成人工视觉自检并独立记录用户批准状态。

## 试作中的决策依据

- 角色样稿有明显色块周期。直接按主体高度缩放时，预期占一个像素的帽顶暗带变成两行，即使色数和 alpha 检查已通过。改用近似横纵网格取样后，再修正帽冠、衣褶与金属高光。保留帽檐与交叠处需要的厚暗部。
- 整景样稿的边缘局部接近固定周期，横向原点并不一致。选择能保留远山色阶的最近邻底稿，在原生尺寸清理孤立近色像素，保留主体形状及原有光照。修改数量、尺寸和颜色预算是这张样稿的参数。
- 训练设施、雾夜礁岸和雪原哨站先有独立的远景、地图和前景参考。Aseprite 收尾校正了透明度、材质色阶和景深层级。训练设施还恢复细电缆及通行开口。技术交付检查覆盖独立 PNG 叠合、预览和重开导出，美术反馈单独记录。
