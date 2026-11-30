; Intel 8085 Assembly Language Programs (Unit 1)
; Assembler style: standard 8085 mnemonics with hex addresses

; -------------------------------------------------------------------
; Program 1: 8-bit Addition of Two Numbers with Carry (2000H, 2001H -> 2002H, 2003H)
; -------------------------------------------------------------------
        LXI H, 2000H    ; HL points to first operand
        MOV A, M        ; A <- [2000H]
        INX H           ; HL <- 2001H
        ADD M           ; A <- A + [2001H], updates CY
        MVI C, 00H      ; Clear carry counter
        JNC STORE_SUM   ; Skip increment if CY == 0
        INR C           ; C <- 01H
STORE_SUM:
        INX H           ; HL <- 2002H
        MOV M, A        ; Store 8-bit sum
        INX H           ; HL <- 2003H
        MOV M, C        ; Store carry byte
        HLT

; -------------------------------------------------------------------
; Program 2: Find Largest Element in an Array
; Count at 2100H, elements start at 2101H, result stored at 2200H
; -------------------------------------------------------------------
        LXI H, 2100H    ; HL -> array length
        MOV C, M        ; C = count
        INX H           ; HL -> first element
        MOV A, M        ; Assume first element is max
        DCR C           ; Remaining comparisons = count - 1
        JZ DONE_MAX
LOOP_MAX:
        INX H
        CMP M           ; Compare A with [HL] (sets CY if A < M)
        JNC SKIP_UPDATE ; Keep A if A >= [HL]
        MOV A, M        ; Update max in A
SKIP_UPDATE:
        DCR C
        JNZ LOOP_MAX
DONE_MAX:
        STA 2200H       ; Store largest byte at 2200H
        HLT

; -------------------------------------------------------------------
; Program 3: Block Transfer of N Bytes (2300H -> 2400H, count in B)
; -------------------------------------------------------------------
        LXI H, 2300H    ; Source pointer
        LXI D, 2400H    ; Destination pointer
        MVI B, 05H      ; Transfer 5 bytes
NEXT_BYTE:
        MOV A, M        ; Read from source
        STAX D          ; Write to destination [DE]
        INX H
        INX D
        DCR B
        JNZ NEXT_BYTE
        HLT
