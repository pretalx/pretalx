### V2-048 `find_slots`
`common/components.py:79-88` · hàm · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `nodelist` | tham số | `Iterable[Node]` | danh sách rỗng; danh sách chứa `SlotNode`, `ComponentNode` (có hoặc không có `SlotNode` lồng bên trong), hoặc node thường có `child_nodelists` (rỗng, trỏ tới thuộc tính `None`/rỗng, hoặc trỏ tới danh sách node con chứa `SlotNode`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `nodelist` rỗng | Generator không yield phần tử nào (`[]`) |
| Node là `SlotNode` | Yield trực tiếp node đó |
| Node là `ComponentNode` | Bỏ qua, không duyệt sâu vào node con của component lồng nhau |
| Node thường (không phải `SlotNode`, không phải `ComponentNode`) | Duyệt qua từng tên thuộc tính trong `node.child_nodelists`; nếu `getattr(node, attribute, None)` khác rỗng thì đệ quy yield các `SlotNode` tìm được trong danh sách con |
