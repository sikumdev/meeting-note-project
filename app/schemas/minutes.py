from pydantic import BaseModel, Field 

class MinutesRequest(BaseModel):
    text: str =Field(min_length=5,max_length=5000)

class ActionItem(BaseModel):
    assignee: str = Field(description="담당자 이름")
    task:     str = Field(description="업무 내용")
    due:      str = Field(description="기한 (YYYY-MM-DD 형식)")
 
class MeetingMinutes(BaseModel):
    title:        str              = Field(description="회의 제목")
    decisions:    list[str]        = Field(description="결정 사항 목록")
    action_items: list[ActionItem] = Field(description="액션 아이템 목록")
    next_agenda:  list[str]        = Field(description="다음 회의 안건")


'''
{
  "summary": "결제 API 응답 지연 장애 대응 논의",
  "urgency": "높음",
  "attendees": ["김철수", "이영희", "박민수"],
  "action_items": [
    {"assignee": "이영희", "task": "로그 분석 및 원인 파악", "due": "오늘 중"},
    {"assignee": "박민수", "task": "서버 증설 검토", "due": "내일 오전까지"}
  ],
  "next_agenda": ["장애 원인 공유", "증설 결과 확인"]
}
'''