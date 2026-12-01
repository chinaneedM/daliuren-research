"""Small frozen case vectors transcribed from existing public research summaries.

No photographs, lengthy excerpts or personal identifiers are included.
"""
from .case_replay import CaseRecord, Observation, ReplayInput
from .chart_record import SelectedChartInput

ARCHIVE = "study/SESSION-0118-JINZHEN-C1-PP60-63-FOUR-LESSON-RELATION-SCOPE-R1.md"
CAREER = "study/SESSION-0273-JINZHEN-VOL4-PP185-187-DINGCHOU-CAREER-CASE-AUDIT-R1.md"


def fields(scope, field, values):
    return tuple(Observation("/"+scope+"/"+str(i)+"/"+field, value, "archived original diagram")
                 for i,value in enumerate(values,1))


def source_case(key, pages, header, observations, alternatives=(), archive=ARCHIVE):
    return CaseRecord(key, "DLR-SRC-0001", pages, archive, header, observations,
                      (ReplayInput("header",header,"printed input",True),)+alternatives)


def frozen_cases():
    c1=SelectedChartInput("丙","辰","申","丑")
    c2=SelectedChartInput("甲","午","未","卯")
    c3=SelectedChartInput("辛","巳","亥","申")
    c4=SelectedChartInput("辛","丑","亥","酉")
    c5=SelectedChartInput("丁","丑","午","未",current_year_branch="申")
    return (
        source_case("JINZHEN-C1-BINGCHEN","pp60–63",c1,
            fields("lessons","heaven","子未亥午")+
            fields("lessons","general",("玄武","朱雀","太阴","六合"))+
            fields("transmissions","heaven","午丑申")+
            fields("transmissions","general",("六合","太常","腾蛇"))),
        source_case("JINZHEN-C1-JIAWU","pp60–63",c2,
            fields("lessons","heaven","午戌戌寅")+
            fields("lessons","general",("天后","六合","六合","白虎"))+
            fields("transmissions","heaven","寅午戌")+
            fields("transmissions","general",("白虎","天后","六合"))),
        source_case("JINZHEN-C1-XINSI","pp60–63",c3,fields("lessons","heaven","未辰寅亥"),
            (ReplayInput("diagram_offset",SelectedChartInput("辛","巳","亥","寅"),
                         "Hypothesis retaining month general; not established historical hour"),)),
        source_case("JINZHEN-C1-XINCHOU","pp60–63",c4,fields("lessons","heaven","卯申午亥"),
            (ReplayInput("diagram_offset",SelectedChartInput("辛","丑","亥","午"),
                         "Hypothesis retaining month general; no printed transmissions"),)),
        source_case("JINZHEN-P185-DINGCHOU","pp185–187",c5,
            fields("lessons","heaven","午巳子亥")+
            fields("lessons","general",("白虎","天空","腾蛇","贵人"))+
            fields("transmissions","heaven","子亥戌")+
            (Observation("/transmissions/2/general","青龙","archived printed diagram"),),
            archive=CAREER),
    )
