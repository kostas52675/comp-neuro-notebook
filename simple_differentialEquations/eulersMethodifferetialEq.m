clear;
clc;
close all;
T=10;
Trow=nan(20,1);
timeRow=zeros(20,1);
Trow(1)=T;
timeRow(1)=0;
rateofChange=0.2*(20-T);
Dt=2;
for i=2:20
   Trow(i)=Trow(i-1)+rateofChange*Dt;
   timeRow(i)=timeRow(i-1)+Dt;
   rateofChange=0.2*(20-Trow(i)); 
end

figure;
plot(timeRow,Trow, 'b-', 'LineWidth',2);
xlabel("time t");
ylabel("Temperature T");
ylim([0,30]);

DtRow(0:0.01:4);
MatEulersDt=nan(numel(DtRow),numel(Trow));
for i=1:numel(DtRow)
    MatEulersDt(i,j)=EulersMethod(Trow,timeRow,rateofChange,DtRow(i));
end

function MatEulersDt=EulersMethod(Trow,timeRow,rateofChange,DtRow(i))
    Trow(1)=0;
    timeRow(1)=0;
    rateofChange=0.2*(20-T);
    for i=1:numel(Trow)
       Trow(i)=Trow(i-1)+rateofChange*DtRow(i);
       timeRow(i)=timeRow(i-1)+Dt;
       rateofChange=0.2*(20-Trow(i)); 
    end
end