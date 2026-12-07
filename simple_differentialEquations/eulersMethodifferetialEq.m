clear;
clc;
close all;
T=10;
Trow=nan(20,1);
timeRow=zeros(20,1);
Trow(1)=T;
timeRow(1)=0;
exactEq=0.2*(20-T);
Dt=2;
for i=2:20
   Trow(i)=Trow(i-1)+exactEq*Dt;
   timeRow(i)=timeRow(i-1)+Dt;
   exactEq=0.2*(20-Trow(i)); 
end

figure;
plot(timeRow,Trow, 'b-', 'LineWidth',2);
xlabel("time t");
ylabel("Temperature T");
ylim([0,30]);

figure;
DtRow=(0:0.01:5);
MatEulersDt=nan(numel(DtRow),numel(Trow));
for i=1:numel(DtRow)
    MatEulersDt(i,:)=EulersMethod(Trow,timeRow,DtRow(i));
end

function MatEulersDt=EulersMethod(Trow,timeRow,Dt)
    Trow(1)=10;
    timeRow(1)=0;
    rateofChange=0.2*(20-Trow(1));
    for i=2:numel(Trow)
       Trow(i)=Trow(i-1)+rateofChange*Dt;
       timeRow(i)=timeRow(i-1)+Dt;
       rateofChange=0.2*(20-Trow(i)); 
    end
    MatEulersDt=Trow;
    hold on;
    plot(timeRow,Trow, 'b-', 'LineWidth',2);
end
hold on;
DtRow=[0.5,2,4];
% exactEq=nan(20,3);
% for i=1:numel(DtRow)
%    exactEq(1,i)=15;
%    timeRow(1)=0;
%    for j=2:numel(Trow)
%        exactEq(j,i)=20-5*exp(-0.2*timeRow(j));
%        timeRow(j)=timeRow(j-1)+DtRow(i);
%    end
%    plot(timeRow,exactEq, 'r-', 'LineWidth',2);
% end
tExact = 0:0.01:40;
TExact = 20 - 5*exp(-0.2*tExact);
plot(tExact, TExact, 'r-', 'LineWidth', 2, 'DisplayName', 'Exact');
xlabel("time t");
ylabel("Temperature T");
xlabel("time t");
ylabel("Temperature T");   
ylim([0,30]);

figure;
hold on;
colorsDt = lines(numel(DtRow));
for i=1:numel(DtRow)
   TEuler=nan(20,1);
   tEuler=zeros(20,1);
   TEuler(1)=15;
   tEuler(1)=0;
   rateofChange=0.2*(20-TEuler(1));
   for j=2:20
       TEuler(j)=TEuler(j-1)+rateofChange*DtRow(i);
       tEuler(j)=tEuler(j-1)+DtRow(i);
       rateofChange=0.2*(20-TEuler(j));
   end
   plot(tEuler,TEuler,'-o','Color',colorsDt(i,:),'LineWidth',1.5, ...
       'DisplayName',sprintf('Euler Dt=%.1f',DtRow(i)));
end

xlabel("time t");
ylabel("Temperature T");
xlim([0,40]);
ylim([14,21]);
legend('Location','southeast');
