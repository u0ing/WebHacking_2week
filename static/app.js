// 폼 제출 시 실행되는 함수
function checkForm() {
  // title 입력칸의 값을 가져옴
  let title = document.getElementById("title").value;

  // 제목이 비어있으면
  if (title === "") {
    alert("제목을 입력해주세요!");
    return false;
  }

  return true;
}
