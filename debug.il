attribute \generator "Amaranth"
attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:70"
attribute \top 1
module \top

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:82"
  wire width 9 signed \bpe_act0_ext

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:86"
  wire width 9 signed \bpe_term0

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:82"
  wire width 9 signed \bpe_act1_ext

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:86"
  wire width 9 signed \bpe_term1

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:82"
  wire width 9 signed \bpe_act2_ext

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:86"
  wire width 9 signed \bpe_term2

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:82"
  wire width 9 signed \bpe_act3_ext

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:86"
  wire width 9 signed \bpe_term3

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:113"
  wire width 10 signed \bpe_l0_0_a

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:117"
  wire width 10 signed \bpe_l0_0_b

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:121"
  wire width 10 signed \bpe_l0_0_sum

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:113"
  wire width 10 signed \bpe_l0_2_a

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:117"
  wire width 10 signed \bpe_l0_2_b

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:121"
  wire width 10 signed \bpe_l0_2_sum

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:113"
  wire width 11 signed \bpe_l1_0_a

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:117"
  wire width 11 signed \bpe_l1_0_b

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:121"
  wire width 11 signed \bpe_l1_0_sum

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:140"
  wire width 32 signed \bpe_acc_next

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:45"
  wire width 32 input 0  \bpe_activations

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:49"
  wire width 4 input 1  \bpe_weight_signs

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:50"
  wire width 1 input 2  \bpe_in_valid

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:51"
  wire width 1 input 3  \bpe_last

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:52"
  wire width 1 input 4  \bpe_acc_clear

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\.venv\\Lib\\site-packages\\amaranth\\hdl\\_ir.py:283"
  wire width 1 input 5  \clk

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\.venv\\Lib\\site-packages\\amaranth\\hdl\\_ir.py:283"
  wire width 1 input 6  \rst

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:121"
  wire width 11 output 7  signed \bpe_chunk_sum

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:59"
  attribute \init 32'00000000000000000000000000000000
  wire width 32 output 8  signed \bpe_accumulator

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:63"
  attribute \init 32'00000000000000000000000000000000
  wire width 32 output 9  signed \bpe_result

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:67"
  attribute \init 1'0
  wire width 1 output 10  \bpe_result_valid

  wire width 10 $1

  wire width 10 $2

  wire width 10 $3

  wire width 10 $4

  wire width 10 $5

  wire width 10 $6

  wire width 10 $7

  wire width 10 $8

  wire width 11 $9

  wire width 11 $10

  wire width 12 $11

  wire width 33 $12

  wire width 1 $13

  wire width 32 $14

  wire width 32 $15

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:95"
  cell $neg $16
    parameter \A_SIGNED 1
    parameter \A_WIDTH 8
    parameter \Y_WIDTH 10
    connect \A \bpe_activations [7:0]
    connect \Y $1
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:95"
  cell $mux $17
    parameter \WIDTH 10
    connect \S \bpe_weight_signs [0]
    connect \A { \bpe_activations [7] \bpe_activations [7] \bpe_activations [7:0] }
    connect \B $1 [9:0]
    connect \Y $2
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:95"
  cell $neg $18
    parameter \A_SIGNED 1
    parameter \A_WIDTH 8
    parameter \Y_WIDTH 10
    connect \A \bpe_activations [15:8]
    connect \Y $3
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:95"
  cell $mux $19
    parameter \WIDTH 10
    connect \S \bpe_weight_signs [1]
    connect \A { \bpe_activations [15] \bpe_activations [15] \bpe_activations [15:8] }
    connect \B $3 [9:0]
    connect \Y $4
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:95"
  cell $neg $20
    parameter \A_SIGNED 1
    parameter \A_WIDTH 8
    parameter \Y_WIDTH 10
    connect \A \bpe_activations [23:16]
    connect \Y $5
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:95"
  cell $mux $21
    parameter \WIDTH 10
    connect \S \bpe_weight_signs [2]
    connect \A { \bpe_activations [23] \bpe_activations [23] \bpe_activations [23:16] }
    connect \B $5 [9:0]
    connect \Y $6
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:95"
  cell $neg $22
    parameter \A_SIGNED 1
    parameter \A_WIDTH 8
    parameter \Y_WIDTH 10
    connect \A \bpe_activations [31:24]
    connect \Y $7
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:95"
  cell $mux $23
    parameter \WIDTH 10
    connect \S \bpe_weight_signs [3]
    connect \A { \bpe_activations [31] \bpe_activations [31] \bpe_activations [31:24] }
    connect \B $7 [9:0]
    connect \Y $8
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:129"
  cell $add $24
    parameter \A_SIGNED 1
    parameter \B_SIGNED 1
    parameter \A_WIDTH 9
    parameter \B_WIDTH 9
    parameter \Y_WIDTH 11
    connect \A $2 [8:0]
    connect \B $4 [8:0]
    connect \Y $9
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:129"
  cell $add $25
    parameter \A_SIGNED 1
    parameter \B_SIGNED 1
    parameter \A_WIDTH 9
    parameter \B_WIDTH 9
    parameter \Y_WIDTH 11
    connect \A $6 [8:0]
    connect \B $8 [8:0]
    connect \Y $10
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:129"
  cell $add $26
    parameter \A_SIGNED 1
    parameter \B_SIGNED 1
    parameter \A_WIDTH 10
    parameter \B_WIDTH 10
    parameter \Y_WIDTH 12
    connect \A $9 [9:0]
    connect \B $10 [9:0]
    connect \Y $11
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:145"
  cell $add $27
    parameter \A_SIGNED 1
    parameter \B_SIGNED 1
    parameter \A_WIDTH 32
    parameter \B_WIDTH 11
    parameter \Y_WIDTH 33
    connect \A \bpe_accumulator [31:0]
    connect \B $11 [10:0]
    connect \Y $12
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:67"
  process $28
    assign $13 [0] 1'0
    switch { \bpe_in_valid [0] \bpe_acc_clear [0] }
      case 2'-1
      case 2'1-
        switch \bpe_last [0]
          case 1'1
            assign $13 [0] 1'1
        end
    end
    switch \rst [0]
      case 1'1
        assign $13 [0] 1'0
    end
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:67"
  cell $dff $29
    parameter \WIDTH 1
    parameter \CLK_POLARITY 1
    connect \D $13 [0]
    connect \CLK \clk [0]
    connect \Q \bpe_result_valid
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:59"
  process $30
    assign $14 [31:0] \bpe_accumulator [31:0]
    switch { \bpe_in_valid [0] \bpe_acc_clear [0] }
      case 2'-1
        assign $14 [31:0] 32'00000000000000000000000000000000
      case 2'1-
        assign $14 [31:0] $12 [31:0]
    end
    switch \rst [0]
      case 1'1
        assign $14 [31:0] 32'00000000000000000000000000000000
    end
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:59"
  cell $dff $31
    parameter \WIDTH 32
    parameter \CLK_POLARITY 1
    connect \D $14 [31:0]
    connect \CLK \clk [0]
    connect \Q \bpe_accumulator
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:63"
  process $32
    assign $15 [31:0] \bpe_result [31:0]
    switch { \bpe_in_valid [0] \bpe_acc_clear [0] }
      case 2'-1
        assign $15 [31:0] 32'00000000000000000000000000000000
      case 2'1-
        switch \bpe_last [0]
          case 1'1
            assign $15 [31:0] $12 [31:0]
        end
    end
    switch \rst [0]
      case 1'1
        assign $15 [31:0] 32'00000000000000000000000000000000
    end
  end

  attribute \src "C:\\Users\\Nitin\\Documents\\Flux-Core\\binary_weight_pe.py:63"
  cell $dff $33
    parameter \WIDTH 32
    parameter \CLK_POLARITY 1
    connect \D $15 [31:0]
    connect \CLK \clk [0]
    connect \Q \bpe_result
  end

connect \bpe_act0_ext { \bpe_activations [7] \bpe_activations [7:0] }
connect \bpe_term0 $2 [8:0]
connect \bpe_act1_ext { \bpe_activations [15] \bpe_activations [15:8] }
connect \bpe_term1 $4 [8:0]
connect \bpe_act2_ext { \bpe_activations [23] \bpe_activations [23:16] }
connect \bpe_term2 $6 [8:0]
connect \bpe_act3_ext { \bpe_activations [31] \bpe_activations [31:24] }
connect \bpe_term3 $8 [8:0]
connect \bpe_l0_0_a { $2 [8] $2 [8:0] }
connect \bpe_l0_0_b { $4 [8] $4 [8:0] }
connect \bpe_l0_0_sum $9 [9:0]
connect \bpe_l0_2_a { $6 [8] $6 [8:0] }
connect \bpe_l0_2_b { $8 [8] $8 [8:0] }
connect \bpe_l0_2_sum $10 [9:0]
connect \bpe_l1_0_a { $9 [9] $9 [9:0] }
connect \bpe_l1_0_b { $10 [9] $10 [9:0] }
connect \bpe_l1_0_sum $11 [10:0]
connect \bpe_acc_next $12 [31:0]
connect \bpe_chunk_sum $11 [10:0]

end

