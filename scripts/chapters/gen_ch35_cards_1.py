# -*- coding: utf-8 -*-
# 块1：简介 T0-T2（工业化、孙中山革命、五四与新文化）

CARDS += [
 PK("china-industrialization-overview", "term", "concept", "中国工业化与通商口岸", "Industrialization and Treaty Ports in China", T0,
    "中国工业化始于清末，1937年日本入侵后放缓，通商口岸与上海是现代化最明显的地点。",
    "Chinese industrialization began in the late Qing, slowed after the 1937 Japanese invasion, with treaty ports and Shanghai as the most visibly modern sites.",
    [("start", "中国的工业化进程始于清末，当1937年日本入侵后，这一发展变得更为缓慢，开设于通商口岸的海外公司也在以农业为主要目的的广大农村地区异常缓慢地发展着"),
     ("shanghai", "在众多的通商口岸中，上海的现代化特征最为明显，这不仅表现在它所具有的大规模生产基础中，还表现在它对西方影响的广泛接纳上")],
    "「1937年日本入侵」照录原文表述。", [], []),

 PK("sun-yat-sen-revolution", "person", "other", "孙中山", "Sun Yat-sen", T1,
    "领导革命推翻清王朝、短暂任民国总统、后成为国民党领袖并提出三民主义的政治家。",
    "The politician who led the revolution toppling the Qing, briefly served as president, then led the Nationalists and proposed the Three Principles of the People.",
    [("revolution", "清王朝统治者反对改革的态度引起了当时社会的不满，这也直接引发了一场由孙中山（Sun Yat-sen）领导的革命运动，清王朝由此覆灭"),
     ("president", "在军队领导人袁世凯（Yuan Shikai）之前，孙中山曾短暂地担任过新民主共和国的总统，后来，曾任清政府总理的袁世凯取代了他的职位，孙中山便成为了全新的政治党派——国民党的领导者"),
     ("three-principles", "1924年的第一次政党会议中，国民党接受了孙中山的三民主义：民族、民权、民生"),
     ("cooperation", "由于未能成功地获得西方国家的支持，孙中山在国民党与共产党间建立了合作关系，并在接受了俄国的支持后按照苏维埃阵线重组了自己的政党"),
     ("death", "1925年，孙中山逝世，政党的领导权被移交给曾领导军队发起北伐战争掌控中国南方及中部地区的蒋介石（Chiang Kai-shek）")],
    "人物生卒年在源件中未载，照录不补。", [], []),

 PK("chiang-kai-shek-nanjing-decade", "person", "other", "蒋介石与南京十年", "Chiang Kai-shek and the Nanjing Decade", T1,
    "接管国民党、清党并与共产党长期内战，定都南京，1927至1937年称南京十年。",
    "The leader who took over the Nationalists, purged the communists, and made Nanjing his capital, naming 1927-1937 the Nanjing Decade.",
    [("purge", "他不仅不再延续孙中山倡导的国共合作关系，还处决了共产党的许多领导者，此后，国民党和共产党之间发生了长时间的内战"),
     ("capital", "蒋介石选择南京作为新政府的首都，从1927年到1937年的执政时期也被称为“南京十年”"),
     ("new-life", "由蒋介石号召的“新生活运动”主旨在于加强个人纪律、打造个性、反对浪费与腐败，国民党试图通过 宣传活动和对不守条约之人加以惩罚来实现运动的主张")],
    "「宣传 活动」转写空格照录。", [], []),

 PK("may-fourth-movement", "event", "movement_milestone", "五四运动", "The May Fourth Movement", T2,
    "1919年由《凡尔赛条约》确认日本在胶州权力所引发的学生与知识分子运动。",
    "The 1919 student and intellectual movement triggered by the Versailles Treaty confirming Japanese power in Jiaozhou.",
    [("versailles", "一战之后的《凡 《尔赛条约》也确认了日本在胶州的权力，这也成为1919年中国五四运动的导火索"),
     ("condemn", "学生与知识分子在这场运动中谴责了发展缓慢的中国现代化进程，数以百计的新刊物抨击了中国的传统，并赞美了国外关于社会及文化的思想"),
     ("party", "数以百计的新刊物抨击了中国的传统，并赞美了国外关于社会及文化的思想。1921年，中国共产党正式成立")],
    "「《凡 《尔赛条约》」转写异常照录不改写。", [], []),

 PK("washington-conference-open-door", "event", "other", "华盛顿会议与门户开放", "Washington Conference and Open Door Policy", T2,
    "1921至1922年外国势力会议否认日本对胶州主权、肯定门户开放政策。",
    "The 1921-1922 conference of foreign powers that denied Japanese sovereignty over Jiaozhou and affirmed the Open Door Policy.",
    [("conference", "1921年至1922年间，一群外国势力召开了华盛顿会议，他们签署的条约中否认了日本对胶州的主权，同时也肯定了“门户开放政策”"),
     ("effect", "这为他们在中国的通商口岸提供了相当大的自由，也决定了国外公司及企业家能够继续在中国的经济发展中扮演一个重要的角色")],
    "会议与政策表述照录。", [], []),

 PK("japan-invasion-northeast", "event", "other", "日本侵华与东北", "Japanese Invasion of Northeast China", T2,
    "1931年日本入侵中国东北、次年建日伪政府、1936年全面侵华。",
    "Japan's 1931 invasion of Northeast China, the puppet government the next year, and full-scale war five years later.",
    [("invasion", "在两党斗争中渔翁得利的日本于1931年入侵中国东北，并在次年在东北建立了“日伪政府”"),
     ("war", "5年后，日本展开全面侵华战争，挑起了一场关乎中国统一战线的斗争，这很快成为日本实现更大野心的一部分"),
     ("sphere", "他们希望能够通过“大东亚共荣圈”（Greater East Asia Co-Prosperity Sphere）来掌控整个亚洲，二战期间，盟军也在太平洋战场上遇到了日军的挑战")],
    "「日伪政府」「大东亚共荣圈」照录原文表述。", [], []),
]
