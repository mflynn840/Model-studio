# Reusable block implementation checklist

Generated from canonical `docs/tasks/domains/reusable_blocks.jsonl` records. Check only after attaching evidence.

## linear (`ms.block.linear`)

- [ ] `MS-ARCH-BLOCK-000001` Specify mathematical and tensor contract: linear
- [ ] `MS-ARCH-BLOCK-000002` Implement the reusable PyTorch block: linear
- [ ] `MS-ARCH-BLOCK-000003` Verify shape, numerical, and gradient behavior: linear
- [ ] `MS-ARCH-BLOCK-000004` Verify config and checkpoint round-trip: linear
- [ ] `MS-ARCH-BLOCK-000005` Verify portable export and quantization behavior: linear
- [ ] `MS-ARCH-BLOCK-000006` Record target operator compatibility: linear

## embedding (`ms.block.embedding`)

- [ ] `MS-ARCH-BLOCK-000007` Specify mathematical and tensor contract: embedding
- [ ] `MS-ARCH-BLOCK-000008` Implement the reusable PyTorch block: embedding
- [ ] `MS-ARCH-BLOCK-000009` Verify shape, numerical, and gradient behavior: embedding
- [ ] `MS-ARCH-BLOCK-000010` Verify config and checkpoint round-trip: embedding
- [ ] `MS-ARCH-BLOCK-000011` Verify portable export and quantization behavior: embedding
- [ ] `MS-ARCH-BLOCK-000012` Record target operator compatibility: embedding

## conv1d (`ms.block.conv1d`)

- [ ] `MS-ARCH-BLOCK-000013` Specify mathematical and tensor contract: conv1d
- [ ] `MS-ARCH-BLOCK-000014` Implement the reusable PyTorch block: conv1d
- [ ] `MS-ARCH-BLOCK-000015` Verify shape, numerical, and gradient behavior: conv1d
- [ ] `MS-ARCH-BLOCK-000016` Verify config and checkpoint round-trip: conv1d
- [ ] `MS-ARCH-BLOCK-000017` Verify portable export and quantization behavior: conv1d
- [ ] `MS-ARCH-BLOCK-000018` Record target operator compatibility: conv1d

## conv2d (`ms.block.conv2d`)

- [ ] `MS-ARCH-BLOCK-000019` Specify mathematical and tensor contract: conv2d
- [ ] `MS-ARCH-BLOCK-000020` Implement the reusable PyTorch block: conv2d
- [ ] `MS-ARCH-BLOCK-000021` Verify shape, numerical, and gradient behavior: conv2d
- [ ] `MS-ARCH-BLOCK-000022` Verify config and checkpoint round-trip: conv2d
- [ ] `MS-ARCH-BLOCK-000023` Verify portable export and quantization behavior: conv2d
- [ ] `MS-ARCH-BLOCK-000024` Record target operator compatibility: conv2d

## conv3d (`ms.block.conv3d`)

- [ ] `MS-ARCH-BLOCK-000025` Specify mathematical and tensor contract: conv3d
- [ ] `MS-ARCH-BLOCK-000026` Implement the reusable PyTorch block: conv3d
- [ ] `MS-ARCH-BLOCK-000027` Verify shape, numerical, and gradient behavior: conv3d
- [ ] `MS-ARCH-BLOCK-000028` Verify config and checkpoint round-trip: conv3d
- [ ] `MS-ARCH-BLOCK-000029` Verify portable export and quantization behavior: conv3d
- [ ] `MS-ARCH-BLOCK-000030` Record target operator compatibility: conv3d

## transposed convolution (`ms.block.transposed_convolution`)

- [ ] `MS-ARCH-BLOCK-000031` Specify mathematical and tensor contract: transposed convolution
- [ ] `MS-ARCH-BLOCK-000032` Implement the reusable PyTorch block: transposed convolution
- [ ] `MS-ARCH-BLOCK-000033` Verify shape, numerical, and gradient behavior: transposed convolution
- [ ] `MS-ARCH-BLOCK-000034` Verify config and checkpoint round-trip: transposed convolution
- [ ] `MS-ARCH-BLOCK-000035` Verify portable export and quantization behavior: transposed convolution
- [ ] `MS-ARCH-BLOCK-000036` Record target operator compatibility: transposed convolution

## depthwise convolution (`ms.block.depthwise_convolution`)

- [ ] `MS-ARCH-BLOCK-000037` Specify mathematical and tensor contract: depthwise convolution
- [ ] `MS-ARCH-BLOCK-000038` Implement the reusable PyTorch block: depthwise convolution
- [ ] `MS-ARCH-BLOCK-000039` Verify shape, numerical, and gradient behavior: depthwise convolution
- [ ] `MS-ARCH-BLOCK-000040` Verify config and checkpoint round-trip: depthwise convolution
- [ ] `MS-ARCH-BLOCK-000041` Verify portable export and quantization behavior: depthwise convolution
- [ ] `MS-ARCH-BLOCK-000042` Record target operator compatibility: depthwise convolution

## separable convolution (`ms.block.separable_convolution`)

- [ ] `MS-ARCH-BLOCK-000043` Specify mathematical and tensor contract: separable convolution
- [ ] `MS-ARCH-BLOCK-000044` Implement the reusable PyTorch block: separable convolution
- [ ] `MS-ARCH-BLOCK-000045` Verify shape, numerical, and gradient behavior: separable convolution
- [ ] `MS-ARCH-BLOCK-000046` Verify config and checkpoint round-trip: separable convolution
- [ ] `MS-ARCH-BLOCK-000047` Verify portable export and quantization behavior: separable convolution
- [ ] `MS-ARCH-BLOCK-000048` Record target operator compatibility: separable convolution

## grouped dilated convolution (`ms.block.grouped_dilated_convolution`)

- [ ] `MS-ARCH-BLOCK-000049` Specify mathematical and tensor contract: grouped dilated convolution
- [ ] `MS-ARCH-BLOCK-000050` Implement the reusable PyTorch block: grouped dilated convolution
- [ ] `MS-ARCH-BLOCK-000051` Verify shape, numerical, and gradient behavior: grouped dilated convolution
- [ ] `MS-ARCH-BLOCK-000052` Verify config and checkpoint round-trip: grouped dilated convolution
- [ ] `MS-ARCH-BLOCK-000053` Verify portable export and quantization behavior: grouped dilated convolution
- [ ] `MS-ARCH-BLOCK-000054` Record target operator compatibility: grouped dilated convolution

## residual block (`ms.block.residual_block`)

- [ ] `MS-ARCH-BLOCK-000055` Specify mathematical and tensor contract: residual block
- [ ] `MS-ARCH-BLOCK-000056` Implement the reusable PyTorch block: residual block
- [ ] `MS-ARCH-BLOCK-000057` Verify shape, numerical, and gradient behavior: residual block
- [ ] `MS-ARCH-BLOCK-000058` Verify config and checkpoint round-trip: residual block
- [ ] `MS-ARCH-BLOCK-000059` Verify portable export and quantization behavior: residual block
- [ ] `MS-ARCH-BLOCK-000060` Record target operator compatibility: residual block

## bottleneck block (`ms.block.bottleneck_block`)

- [ ] `MS-ARCH-BLOCK-000061` Specify mathematical and tensor contract: bottleneck block
- [ ] `MS-ARCH-BLOCK-000062` Implement the reusable PyTorch block: bottleneck block
- [ ] `MS-ARCH-BLOCK-000063` Verify shape, numerical, and gradient behavior: bottleneck block
- [ ] `MS-ARCH-BLOCK-000064` Verify config and checkpoint round-trip: bottleneck block
- [ ] `MS-ARCH-BLOCK-000065` Verify portable export and quantization behavior: bottleneck block
- [ ] `MS-ARCH-BLOCK-000066` Record target operator compatibility: bottleneck block

## inverted residual block (`ms.block.inverted_residual_block`)

- [ ] `MS-ARCH-BLOCK-000067` Specify mathematical and tensor contract: inverted residual block
- [ ] `MS-ARCH-BLOCK-000068` Implement the reusable PyTorch block: inverted residual block
- [ ] `MS-ARCH-BLOCK-000069` Verify shape, numerical, and gradient behavior: inverted residual block
- [ ] `MS-ARCH-BLOCK-000070` Verify config and checkpoint round-trip: inverted residual block
- [ ] `MS-ARCH-BLOCK-000071` Verify portable export and quantization behavior: inverted residual block
- [ ] `MS-ARCH-BLOCK-000072` Record target operator compatibility: inverted residual block

## dense connectivity (`ms.block.dense_connectivity`)

- [ ] `MS-ARCH-BLOCK-000073` Specify mathematical and tensor contract: dense connectivity
- [ ] `MS-ARCH-BLOCK-000074` Implement the reusable PyTorch block: dense connectivity
- [ ] `MS-ARCH-BLOCK-000075` Verify shape, numerical, and gradient behavior: dense connectivity
- [ ] `MS-ARCH-BLOCK-000076` Verify config and checkpoint round-trip: dense connectivity
- [ ] `MS-ARCH-BLOCK-000077` Verify portable export and quantization behavior: dense connectivity
- [ ] `MS-ARCH-BLOCK-000078` Record target operator compatibility: dense connectivity

## feature pyramid network (`ms.block.feature_pyramid_network`)

- [ ] `MS-ARCH-BLOCK-000079` Specify mathematical and tensor contract: feature pyramid network
- [ ] `MS-ARCH-BLOCK-000080` Implement the reusable PyTorch block: feature pyramid network
- [ ] `MS-ARCH-BLOCK-000081` Verify shape, numerical, and gradient behavior: feature pyramid network
- [ ] `MS-ARCH-BLOCK-000082` Verify config and checkpoint round-trip: feature pyramid network
- [ ] `MS-ARCH-BLOCK-000083` Verify portable export and quantization behavior: feature pyramid network
- [ ] `MS-ARCH-BLOCK-000084` Record target operator compatibility: feature pyramid network

## pooling and adaptive pooling (`ms.block.pooling_and_adaptive_pooling`)

- [ ] `MS-ARCH-BLOCK-000085` Specify mathematical and tensor contract: pooling and adaptive pooling
- [ ] `MS-ARCH-BLOCK-000086` Implement the reusable PyTorch block: pooling and adaptive pooling
- [ ] `MS-ARCH-BLOCK-000087` Verify shape, numerical, and gradient behavior: pooling and adaptive pooling
- [ ] `MS-ARCH-BLOCK-000088` Verify config and checkpoint round-trip: pooling and adaptive pooling
- [ ] `MS-ARCH-BLOCK-000089` Verify portable export and quantization behavior: pooling and adaptive pooling
- [ ] `MS-ARCH-BLOCK-000090` Record target operator compatibility: pooling and adaptive pooling

## batch layer group normalization (`ms.block.batch_layer_group_normalization`)

- [ ] `MS-ARCH-BLOCK-000091` Specify mathematical and tensor contract: batch layer group normalization
- [ ] `MS-ARCH-BLOCK-000092` Implement the reusable PyTorch block: batch layer group normalization
- [ ] `MS-ARCH-BLOCK-000093` Verify shape, numerical, and gradient behavior: batch layer group normalization
- [ ] `MS-ARCH-BLOCK-000094` Verify config and checkpoint round-trip: batch layer group normalization
- [ ] `MS-ARCH-BLOCK-000095` Verify portable export and quantization behavior: batch layer group normalization
- [ ] `MS-ARCH-BLOCK-000096` Record target operator compatibility: batch layer group normalization

## activation functions (`ms.block.activation_functions`)

- [ ] `MS-ARCH-BLOCK-000097` Specify mathematical and tensor contract: activation functions
- [ ] `MS-ARCH-BLOCK-000098` Implement the reusable PyTorch block: activation functions
- [ ] `MS-ARCH-BLOCK-000099` Verify shape, numerical, and gradient behavior: activation functions
- [ ] `MS-ARCH-BLOCK-000100` Verify config and checkpoint round-trip: activation functions
- [ ] `MS-ARCH-BLOCK-000101` Verify portable export and quantization behavior: activation functions
- [ ] `MS-ARCH-BLOCK-000102` Record target operator compatibility: activation functions

## dropout and stochastic depth (`ms.block.dropout_and_stochastic_depth`)

- [ ] `MS-ARCH-BLOCK-000103` Specify mathematical and tensor contract: dropout and stochastic depth
- [ ] `MS-ARCH-BLOCK-000104` Implement the reusable PyTorch block: dropout and stochastic depth
- [ ] `MS-ARCH-BLOCK-000105` Verify shape, numerical, and gradient behavior: dropout and stochastic depth
- [ ] `MS-ARCH-BLOCK-000106` Verify config and checkpoint round-trip: dropout and stochastic depth
- [ ] `MS-ARCH-BLOCK-000107` Verify portable export and quantization behavior: dropout and stochastic depth
- [ ] `MS-ARCH-BLOCK-000108` Record target operator compatibility: dropout and stochastic depth

## multi head attention (`ms.block.multi_head_attention`)

- [ ] `MS-ARCH-BLOCK-000109` Specify mathematical and tensor contract: multi head attention
- [ ] `MS-ARCH-BLOCK-000110` Implement the reusable PyTorch block: multi head attention
- [ ] `MS-ARCH-BLOCK-000111` Verify shape, numerical, and gradient behavior: multi head attention
- [ ] `MS-ARCH-BLOCK-000112` Verify config and checkpoint round-trip: multi head attention
- [ ] `MS-ARCH-BLOCK-000113` Verify portable export and quantization behavior: multi head attention
- [ ] `MS-ARCH-BLOCK-000114` Record target operator compatibility: multi head attention

## grouped query and multi query attention (`ms.block.grouped_query_and_multi_query_attention`)

- [ ] `MS-ARCH-BLOCK-000115` Specify mathematical and tensor contract: grouped query and multi query attention
- [ ] `MS-ARCH-BLOCK-000116` Implement the reusable PyTorch block: grouped query and multi query attention
- [ ] `MS-ARCH-BLOCK-000117` Verify shape, numerical, and gradient behavior: grouped query and multi query attention
- [ ] `MS-ARCH-BLOCK-000118` Verify config and checkpoint round-trip: grouped query and multi query attention
- [ ] `MS-ARCH-BLOCK-000119` Verify portable export and quantization behavior: grouped query and multi query attention
- [ ] `MS-ARCH-BLOCK-000120` Record target operator compatibility: grouped query and multi query attention

## cross attention (`ms.block.cross_attention`)

- [ ] `MS-ARCH-BLOCK-000121` Specify mathematical and tensor contract: cross attention
- [ ] `MS-ARCH-BLOCK-000122` Implement the reusable PyTorch block: cross attention
- [ ] `MS-ARCH-BLOCK-000123` Verify shape, numerical, and gradient behavior: cross attention
- [ ] `MS-ARCH-BLOCK-000124` Verify config and checkpoint round-trip: cross attention
- [ ] `MS-ARCH-BLOCK-000125` Verify portable export and quantization behavior: cross attention
- [ ] `MS-ARCH-BLOCK-000126` Record target operator compatibility: cross attention

## positional encoding and rope (`ms.block.positional_encoding_and_rope`)

- [ ] `MS-ARCH-BLOCK-000127` Specify mathematical and tensor contract: positional encoding and rope
- [ ] `MS-ARCH-BLOCK-000128` Implement the reusable PyTorch block: positional encoding and rope
- [ ] `MS-ARCH-BLOCK-000129` Verify shape, numerical, and gradient behavior: positional encoding and rope
- [ ] `MS-ARCH-BLOCK-000130` Verify config and checkpoint round-trip: positional encoding and rope
- [ ] `MS-ARCH-BLOCK-000131` Verify portable export and quantization behavior: positional encoding and rope
- [ ] `MS-ARCH-BLOCK-000132` Record target operator compatibility: positional encoding and rope

## feed forward and gated feed forward (`ms.block.feed_forward_and_gated_feed_forward`)

- [ ] `MS-ARCH-BLOCK-000133` Specify mathematical and tensor contract: feed forward and gated feed forward
- [ ] `MS-ARCH-BLOCK-000134` Implement the reusable PyTorch block: feed forward and gated feed forward
- [ ] `MS-ARCH-BLOCK-000135` Verify shape, numerical, and gradient behavior: feed forward and gated feed forward
- [ ] `MS-ARCH-BLOCK-000136` Verify config and checkpoint round-trip: feed forward and gated feed forward
- [ ] `MS-ARCH-BLOCK-000137` Verify portable export and quantization behavior: feed forward and gated feed forward
- [ ] `MS-ARCH-BLOCK-000138` Record target operator compatibility: feed forward and gated feed forward

## transformer encoder block (`ms.block.transformer_encoder_block`)

- [ ] `MS-ARCH-BLOCK-000139` Specify mathematical and tensor contract: transformer encoder block
- [ ] `MS-ARCH-BLOCK-000140` Implement the reusable PyTorch block: transformer encoder block
- [ ] `MS-ARCH-BLOCK-000141` Verify shape, numerical, and gradient behavior: transformer encoder block
- [ ] `MS-ARCH-BLOCK-000142` Verify config and checkpoint round-trip: transformer encoder block
- [ ] `MS-ARCH-BLOCK-000143` Verify portable export and quantization behavior: transformer encoder block
- [ ] `MS-ARCH-BLOCK-000144` Record target operator compatibility: transformer encoder block

## transformer decoder block (`ms.block.transformer_decoder_block`)

- [ ] `MS-ARCH-BLOCK-000145` Specify mathematical and tensor contract: transformer decoder block
- [ ] `MS-ARCH-BLOCK-000146` Implement the reusable PyTorch block: transformer decoder block
- [ ] `MS-ARCH-BLOCK-000147` Verify shape, numerical, and gradient behavior: transformer decoder block
- [ ] `MS-ARCH-BLOCK-000148` Verify config and checkpoint round-trip: transformer decoder block
- [ ] `MS-ARCH-BLOCK-000149` Verify portable export and quantization behavior: transformer decoder block
- [ ] `MS-ARCH-BLOCK-000150` Record target operator compatibility: transformer decoder block

## mixture of experts (`ms.block.mixture_of_experts`)

- [ ] `MS-ARCH-BLOCK-000151` Specify mathematical and tensor contract: mixture of experts
- [ ] `MS-ARCH-BLOCK-000152` Implement the reusable PyTorch block: mixture of experts
- [ ] `MS-ARCH-BLOCK-000153` Verify shape, numerical, and gradient behavior: mixture of experts
- [ ] `MS-ARCH-BLOCK-000154` Verify config and checkpoint round-trip: mixture of experts
- [ ] `MS-ARCH-BLOCK-000155` Verify portable export and quantization behavior: mixture of experts
- [ ] `MS-ARCH-BLOCK-000156` Record target operator compatibility: mixture of experts

## rnn lstm gru (`ms.block.rnn_lstm_gru`)

- [ ] `MS-ARCH-BLOCK-000157` Specify mathematical and tensor contract: rnn lstm gru
- [ ] `MS-ARCH-BLOCK-000158` Implement the reusable PyTorch block: rnn lstm gru
- [ ] `MS-ARCH-BLOCK-000159` Verify shape, numerical, and gradient behavior: rnn lstm gru
- [ ] `MS-ARCH-BLOCK-000160` Verify config and checkpoint round-trip: rnn lstm gru
- [ ] `MS-ARCH-BLOCK-000161` Verify portable export and quantization behavior: rnn lstm gru
- [ ] `MS-ARCH-BLOCK-000162` Record target operator compatibility: rnn lstm gru

## temporal convolution (`ms.block.temporal_convolution`)

- [ ] `MS-ARCH-BLOCK-000163` Specify mathematical and tensor contract: temporal convolution
- [ ] `MS-ARCH-BLOCK-000164` Implement the reusable PyTorch block: temporal convolution
- [ ] `MS-ARCH-BLOCK-000165` Verify shape, numerical, and gradient behavior: temporal convolution
- [ ] `MS-ARCH-BLOCK-000166` Verify config and checkpoint round-trip: temporal convolution
- [ ] `MS-ARCH-BLOCK-000167` Verify portable export and quantization behavior: temporal convolution
- [ ] `MS-ARCH-BLOCK-000168` Record target operator compatibility: temporal convolution

## state space block (`ms.block.state_space_block`)

- [ ] `MS-ARCH-BLOCK-000169` Specify mathematical and tensor contract: state space block
- [ ] `MS-ARCH-BLOCK-000170` Implement the reusable PyTorch block: state space block
- [ ] `MS-ARCH-BLOCK-000171` Verify shape, numerical, and gradient behavior: state space block
- [ ] `MS-ARCH-BLOCK-000172` Verify config and checkpoint round-trip: state space block
- [ ] `MS-ARCH-BLOCK-000173` Verify portable export and quantization behavior: state space block
- [ ] `MS-ARCH-BLOCK-000174` Record target operator compatibility: state space block

## graph message passing (`ms.block.graph_message_passing`)

- [ ] `MS-ARCH-BLOCK-000175` Specify mathematical and tensor contract: graph message passing
- [ ] `MS-ARCH-BLOCK-000176` Implement the reusable PyTorch block: graph message passing
- [ ] `MS-ARCH-BLOCK-000177` Verify shape, numerical, and gradient behavior: graph message passing
- [ ] `MS-ARCH-BLOCK-000178` Verify config and checkpoint round-trip: graph message passing
- [ ] `MS-ARCH-BLOCK-000179` Verify portable export and quantization behavior: graph message passing
- [ ] `MS-ARCH-BLOCK-000180` Record target operator compatibility: graph message passing

## upsampling and downsampling (`ms.block.upsampling_and_downsampling`)

- [ ] `MS-ARCH-BLOCK-000181` Specify mathematical and tensor contract: upsampling and downsampling
- [ ] `MS-ARCH-BLOCK-000182` Implement the reusable PyTorch block: upsampling and downsampling
- [ ] `MS-ARCH-BLOCK-000183` Verify shape, numerical, and gradient behavior: upsampling and downsampling
- [ ] `MS-ARCH-BLOCK-000184` Verify config and checkpoint round-trip: upsampling and downsampling
- [ ] `MS-ARCH-BLOCK-000185` Verify portable export and quantization behavior: upsampling and downsampling
- [ ] `MS-ARCH-BLOCK-000186` Record target operator compatibility: upsampling and downsampling

## skip and feature fusion (`ms.block.skip_and_feature_fusion`)

- [ ] `MS-ARCH-BLOCK-000187` Specify mathematical and tensor contract: skip and feature fusion
- [ ] `MS-ARCH-BLOCK-000188` Implement the reusable PyTorch block: skip and feature fusion
- [ ] `MS-ARCH-BLOCK-000189` Verify shape, numerical, and gradient behavior: skip and feature fusion
- [ ] `MS-ARCH-BLOCK-000190` Verify config and checkpoint round-trip: skip and feature fusion
- [ ] `MS-ARCH-BLOCK-000191` Verify portable export and quantization behavior: skip and feature fusion
- [ ] `MS-ARCH-BLOCK-000192` Record target operator compatibility: skip and feature fusion

## fft stft and inverse transforms (`ms.block.fft_stft_and_inverse_transforms`)

- [ ] `MS-ARCH-BLOCK-000193` Specify mathematical and tensor contract: fft stft and inverse transforms
- [ ] `MS-ARCH-BLOCK-000194` Implement the reusable PyTorch block: fft stft and inverse transforms
- [ ] `MS-ARCH-BLOCK-000195` Verify shape, numerical, and gradient behavior: fft stft and inverse transforms
- [ ] `MS-ARCH-BLOCK-000196` Verify config and checkpoint round-trip: fft stft and inverse transforms
- [ ] `MS-ARCH-BLOCK-000197` Verify portable export and quantization behavior: fft stft and inverse transforms
- [ ] `MS-ARCH-BLOCK-000198` Record target operator compatibility: fft stft and inverse transforms

## fir iir and resampling (`ms.block.fir_iir_and_resampling`)

- [ ] `MS-ARCH-BLOCK-000199` Specify mathematical and tensor contract: fir iir and resampling
- [ ] `MS-ARCH-BLOCK-000200` Implement the reusable PyTorch block: fir iir and resampling
- [ ] `MS-ARCH-BLOCK-000201` Verify shape, numerical, and gradient behavior: fir iir and resampling
- [ ] `MS-ARCH-BLOCK-000202` Verify config and checkpoint round-trip: fir iir and resampling
- [ ] `MS-ARCH-BLOCK-000203` Verify portable export and quantization behavior: fir iir and resampling
- [ ] `MS-ARCH-BLOCK-000204` Record target operator compatibility: fir iir and resampling

## complex convolution (`ms.block.complex_convolution`)

- [ ] `MS-ARCH-BLOCK-000205` Specify mathematical and tensor contract: complex convolution
- [ ] `MS-ARCH-BLOCK-000206` Implement the reusable PyTorch block: complex convolution
- [ ] `MS-ARCH-BLOCK-000207` Verify shape, numerical, and gradient behavior: complex convolution
- [ ] `MS-ARCH-BLOCK-000208` Verify config and checkpoint round-trip: complex convolution
- [ ] `MS-ARCH-BLOCK-000209` Verify portable export and quantization behavior: complex convolution
- [ ] `MS-ARCH-BLOCK-000210` Record target operator compatibility: complex convolution

## quantization compatible block patterns (`ms.block.quantization_compatible_block_patterns`)

- [ ] `MS-ARCH-BLOCK-000211` Specify mathematical and tensor contract: quantization compatible block patterns
- [ ] `MS-ARCH-BLOCK-000212` Implement the reusable PyTorch block: quantization compatible block patterns
- [ ] `MS-ARCH-BLOCK-000213` Verify shape, numerical, and gradient behavior: quantization compatible block patterns
- [ ] `MS-ARCH-BLOCK-000214` Verify config and checkpoint round-trip: quantization compatible block patterns
- [ ] `MS-ARCH-BLOCK-000215` Verify portable export and quantization behavior: quantization compatible block patterns
- [ ] `MS-ARCH-BLOCK-000216` Record target operator compatibility: quantization compatible block patterns
